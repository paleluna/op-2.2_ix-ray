"""Start or reuse this checkout's loopback report helper, then open its guide.

The worker is a Python subprocess with no console on Windows. The launcher
keeps no PID/state file, never terminates an unrelated server, and never opens
an occupied loopback URL until the expected helper identity is established.
"""
from __future__ import annotations

import argparse
from contextlib import contextmanager
import hashlib
import http.client
import json
import os
from pathlib import Path
import subprocess
import sys
import time
import webbrowser


PORTS = tuple(range(8765, 8773))
HOST = "127.0.0.1"
SERVICE = "op22-guide-report-server-v1"
HEALTH_PATH = "/api/health"
GUIDE_PATH = "/guide/index.html"
HEALTH_LIMIT = 4096
CONNECT_TIMEOUT = 0.35
STARTUP_TIMEOUT = 8.0
REUSE = "match"
FREE = "free"
BUSY = "busy"


class LaunchError(RuntimeError):
    """The helper cannot be safely started or opened."""


def identify(repo: Path) -> tuple[str, str]:
    repo = repo.resolve(strict=True)
    server = repo / "tools" / "guide_report_server.py"
    if not server.is_file() or not (repo / "guide" / "index.html").is_file():
        raise LaunchError("Guide or tools/guide_report_server.py is missing.")
    repo_id = hashlib.sha256(os.path.normcase(str(repo)).encode("utf-8")).hexdigest()
    server_id = hashlib.sha256(server.read_bytes()).hexdigest()
    return repo_id, server_id


def health(port: int, identity: tuple[str, str]) -> str:
    """Direct loopback GET; never follow redirects, never use a network proxy."""
    connection = http.client.HTTPConnection(HOST, port, timeout=CONNECT_TIMEOUT)
    try:
        try:
            # Distinguish an actually unbound port from any unrelated listener.
            connection.connect()
        except ConnectionRefusedError:
            return FREE
        except OSError:
            return BUSY

        connection.request("GET", HEALTH_PATH, headers={"Connection": "close"})
        response = connection.getresponse()
        if response.status != 200:
            return BUSY
        media_type = response.getheader("Content-Type", "").split(";", 1)[0].strip().lower()
        if media_type != "application/json":
            return BUSY
        length = response.getheader("Content-Length", "")
        if not length.isascii() or not length.isdigit() or not 1 <= int(length) <= HEALTH_LIMIT:
            return BUSY
        payload = response.read(int(length))
        if len(payload) != int(length):
            return BUSY
        candidate = json.loads(payload)
        if not isinstance(candidate, dict) or candidate.get("ok") is not True:
            return BUSY
        if (
            candidate.get("service") == SERVICE
            and candidate.get("repoId") == identity[0]
            and candidate.get("serverId") == identity[1]
        ):
            return REUSE
        return BUSY
    except (OSError, http.client.HTTPException, ValueError, UnicodeError):
        return BUSY
    finally:
        connection.close()


@contextmanager
def repo_launch_mutex(repo_id: str):
    """Serialize simultaneous double-clicks in the same Windows session."""
    if os.name != "nt":
        yield
        return

    import ctypes
    from ctypes import wintypes

    kernel = ctypes.WinDLL("kernel32", use_last_error=True)
    kernel.CreateMutexW.argtypes = [ctypes.c_void_p, wintypes.BOOL, wintypes.LPCWSTR]
    kernel.CreateMutexW.restype = wintypes.HANDLE
    kernel.WaitForSingleObject.argtypes = [wintypes.HANDLE, wintypes.DWORD]
    kernel.WaitForSingleObject.restype = wintypes.DWORD
    kernel.ReleaseMutex.argtypes = [wintypes.HANDLE]
    kernel.ReleaseMutex.restype = wintypes.BOOL
    kernel.CloseHandle.argtypes = [wintypes.HANDLE]
    kernel.CloseHandle.restype = wintypes.BOOL

    handle = kernel.CreateMutexW(None, False, "Local\\OP22GuideLauncher-" + repo_id)
    if not handle:
        raise LaunchError(f"Could not create the local launch lock (Windows error {ctypes.get_last_error()}).")

    acquired = False
    try:
        result = kernel.WaitForSingleObject(handle, 20000)
        # WAIT_OBJECT_0 and WAIT_ABANDONED both confer ownership.
        if result not in (0x00000000, 0x00000080):
            if result == 0x00000102:
                raise LaunchError("Another guide launch is still in progress. Try OPEN_GUIDE.cmd again.")
            raise LaunchError(f"Could not acquire the launch lock (Windows result {result:#x}).")
        acquired = True
        yield
    finally:
        if acquired:
            kernel.ReleaseMutex(handle)
        kernel.CloseHandle(handle)


def guide_url(port: int) -> str:
    return f"http://{HOST}:{port}{GUIDE_PATH}"


def start_worker(repo: Path, port: int):
    args = [
        sys.executable,
        "-B",
        str(repo / "tools" / "guide_report_server.py"),
        "--repo-root",
        str(repo),
        "--port",
        str(port),
    ]
    options = {
        "cwd": str(repo),
        "stdin": subprocess.DEVNULL,
        "stdout": subprocess.DEVNULL,
        "stderr": subprocess.DEVNULL,
        "close_fds": True,
    }
    if os.name == "nt":
        options["creationflags"] = subprocess.CREATE_NO_WINDOW
    else:
        options["start_new_session"] = True
    return subprocess.Popen(args, **options)


def wait_for_worker(process, port: int, identity: tuple[str, str]) -> bool:
    """Wait for a verifiable worker; False means another process won the port."""
    deadline = time.monotonic() + STARTUP_TIMEOUT
    try:
        while time.monotonic() < deadline:
            state = health(port, identity)
            if state == REUSE:
                return True
            return_code = process.poll()
            if return_code is not None:
                # A concurrent local program may have won the bind. Check the
                # now-established listener once rather than assuming it is ours.
                time.sleep(0.15)
                state = health(port, identity)
                if state == REUSE:
                    return True
                if state == BUSY:
                    return False
                raise LaunchError(f"Report helper exited before startup (code {return_code}).")
            time.sleep(0.12)
        raise LaunchError(f"Report helper did not become ready on port {port}.")
    except BaseException:
        # Only the subprocess created above may be stopped; never signal a PID
        # learned from HTTP, a port lookup, or a stale file.
        if process.poll() is None:
            process.terminate()
            try:
                process.wait(timeout=2)
            except subprocess.TimeoutExpired:
                process.kill()
                process.wait(timeout=2)
        raise


def ensure_helper(repo: Path, identity: tuple[str, str]) -> str:
    """Check all allowed ports for a live matching worker before choosing one."""
    with repo_launch_mutex(identity[0]):
        available = []
        for port in PORTS:
            state = health(port, identity)
            if state == REUSE:
                return guide_url(port)
            if state == FREE:
                available.append(port)
        for port in available:
            state = health(port, identity)
            if state == REUSE:
                return guide_url(port)
            if state != FREE:
                continue
            process = start_worker(repo, port)
            if wait_for_worker(process, port, identity):
                return guide_url(port)
        raise LaunchError(
            f"No matching report helper and all loopback ports {PORTS[0]}-{PORTS[-1]} are occupied. "
            "No existing process was stopped."
        )


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo-root", type=Path, default=Path(__file__).resolve().parents[1])
    args = parser.parse_args(argv)
    try:
        repo = args.repo_root.resolve(strict=True)
        identity = identify(repo)
        url = ensure_helper(repo, identity)
        print(f"Guide: {url}", flush=True)
        # On Windows this uses the user's normal browser; no file:// permission
        # overrides or direct access to browser storage are attempted.
        if not webbrowser.open(url, new=2):
            raise LaunchError(f"Could not open the default browser. Open this URL manually: {url}")
        return 0
    except (OSError, LaunchError) as error:
        print(f"Guide startup error: {error}", file=sys.stderr, flush=True)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
