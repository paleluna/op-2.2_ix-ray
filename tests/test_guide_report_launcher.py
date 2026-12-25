"""Launcher-only isolated checks. No browser, no repo, no game, no network."""
from __future__ import annotations
from contextlib import nullcontext
import importlib.util
import json
import os
from pathlib import Path
import tempfile
import threading
import time
import unittest
from unittest.mock import patch, Mock

HERE = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('guide_launcher', HERE/'tools'/'guide_report_launcher.py')
launcher=importlib.util.module_from_spec(spec)
assert spec.loader is not None
spec.loader.exec_module(launcher)
IDENTITY=('a'*64, 'b'*64)


class HealthTests(unittest.TestCase):
    def health(self, overrides=None, *, status=200, headers=None, raw=None, error=None):
        data = dict(ok=True,service=launcher.SERVICE,repoId=IDENTITY[0],serverId=IDENTITY[1])
        if overrides:
            data.update(overrides)
        payload = raw if raw is not None else json.dumps(data).encode()
        response=Mock()
        response.status=status
        h={'Content-Type':'application/json; charset=utf-8','Content-Length':str(len(payload))}
        h.update(headers or {})
        response.getheader.side_effect=lambda name, default=None:h.get(name, default)
        response.read.return_value=payload
        connection=Mock()
        connection.getresponse.return_value=response
        if error is not None:
            connection.connect.side_effect=error
        with patch.object(launcher.http.client,'HTTPConnection',return_value=connection) as constructor:
            state=launcher.health(8765,IDENTITY)
        constructor.assert_called_once_with('127.0.0.1',8765,timeout=launcher.CONNECT_TIMEOUT)
        if error is None:
            connection.request.assert_called_once()
            assert connection.request.call_args.args[:2]==('GET','/api/health')
        connection.close.assert_called_once()
        return state

    def test_exact_identity(self):
        self.assertEqual(self.health(),launcher.REUSE)
    def test_wrong_identity_or_marker(self):
        for altered in [dict(service='other'),dict(repoId='wrong'),dict(serverId='old'),dict(ok=1),dict(ok=False)]:
            with self.subTest(altered=altered):
                self.assertEqual(self.health(altered),launcher.BUSY)
    def test_bounded_content_length_and_type(self):
        for h in [{'Content-Length':'-1'},{'Content-Length':'10000'},{'Content-Length':'bad'},{'Content-Length':'1'},{'Content-Type':'text/html'}]:
            with self.subTest(h=h):
                self.assertEqual(self.health(headers=h),launcher.BUSY)
    def test_no_redirect_or_invalid_json(self):
        self.assertEqual(self.health(status=302),launcher.BUSY)
        self.assertEqual(self.health(raw=b'<not json>'),launcher.BUSY)
    def test_refused_is_free_other_failure_busy(self):
        self.assertEqual(self.health(error=ConnectionRefusedError()),launcher.FREE)
        self.assertEqual(self.health(error=TimeoutError()),launcher.BUSY)


class LifecycleTests(unittest.TestCase):
    def test_existing_later_port_reused_without_spawn(self):
        with patch.object(launcher,'repo_launch_mutex',return_value=nullcontext()), patch.object(launcher,'health',side_effect=lambda p,i:launcher.REUSE if p==8767 else launcher.FREE), patch.object(launcher,'start_worker') as start:
            self.assertEqual(launcher.ensure_helper(HERE,IDENTITY),'http://127.0.0.1:8767/guide/index.html')
            start.assert_not_called()
    def test_unrelated_port_skip(self):
        with patch.object(launcher,'repo_launch_mutex',return_value=nullcontext()), patch.object(launcher,'health',side_effect=lambda p,i:launcher.BUSY if p==8765 else launcher.FREE), patch.object(launcher,'start_worker') as start, patch.object(launcher,'wait_for_worker',return_value=True):
            self.assertEqual(launcher.ensure_helper(HERE,IDENTITY),'http://127.0.0.1:8766/guide/index.html')
            start.assert_called_once_with(HERE,8766)
    def test_all_busy_no_spawn(self):
        with patch.object(launcher,'repo_launch_mutex',return_value=nullcontext()), patch.object(launcher,'health',return_value=launcher.BUSY), patch.object(launcher,'start_worker') as start:
            with self.assertRaises(launcher.LaunchError):
                launcher.ensure_helper(HERE,IDENTITY)
            start.assert_not_called()
    def test_worker_command_is_hidden_and_scoped(self):
        with patch.object(launcher.subprocess,'Popen') as popen:
            launcher.start_worker(HERE,8766)
        args=popen.call_args.args[0]
        kwargs=popen.call_args.kwargs
        self.assertEqual(args[-4:],['--repo-root',str(HERE),'--port','8766'])
        self.assertNotIn('--open',args)
        self.assertNotIn('shell',kwargs)
        self.assertEqual(kwargs['cwd'],str(HERE))
        if os.name=='nt':
            self.assertEqual(kwargs['creationflags'],launcher.subprocess.CREATE_NO_WINDOW)
    def test_successful_worker_no_terminate(self):
        p=Mock()
        with patch.object(launcher,'health',return_value=launcher.REUSE):
            self.assertTrue(launcher.wait_for_worker(p,8765,IDENTITY))
        p.terminate.assert_not_called()
    def test_race_port_occupied_does_not_kill_other(self):
        p=Mock()
        p.poll.return_value=1
        with patch.object(launcher,'health',return_value=launcher.BUSY),patch.object(launcher.time,'sleep'):
            self.assertFalse(launcher.wait_for_worker(p,8765,IDENTITY))
        p.terminate.assert_not_called()
    def test_failed_worker_reports_code(self):
        p=Mock()
        p.poll.return_value=7
        with patch.object(launcher,'health',return_value=launcher.FREE),patch.object(launcher.time,'sleep'):
            with self.assertRaisesRegex(launcher.LaunchError,'code 7'):
                launcher.wait_for_worker(p,8765,IDENTITY)
        p.terminate.assert_not_called()
    def test_timeout_stops_only_own_worker(self):
        p=Mock()
        p.poll.return_value=None
        with patch.object(launcher,'STARTUP_TIMEOUT',0):
            with self.assertRaises(launcher.LaunchError):
                launcher.wait_for_worker(p,8765,IDENTITY)
        p.terminate.assert_called_once()
        p.wait.assert_called_once_with(timeout=2)
    @unittest.skipUnless(os.name=='nt','Windows mutex')
    def test_windows_mutex_serializes_threads(self):
        order=[]
        acquired=threading.Event()
        name='test-'+str(time.time_ns())
        def other():
            acquired.set()
            with launcher.repo_launch_mutex(name):
                order.append('other')
        with launcher.repo_launch_mutex(name):
            t=threading.Thread(target=other)
            t.start()
            self.assertTrue(acquired.wait(2))
            time.sleep(.15)
            self.assertEqual(order,[])
            order.append('main')
        t.join(3)
        self.assertFalse(t.is_alive())
        self.assertEqual(order,['main','other'])
    def test_main_opens_only_proved_url_mocked(self):
        url='http://127.0.0.1:8765/guide/index.html'
        with patch.object(launcher,'identify',return_value=IDENTITY), patch.object(launcher,'ensure_helper',return_value=url), patch.object(launcher.webbrowser,'open',return_value=True) as browser:
            self.assertEqual(launcher.main(['--repo-root',str(HERE)]),0)
            browser.assert_called_once_with(url,new=2)
    def test_main_on_failure_never_opens_browser(self):
        with patch.object(launcher,'identify',return_value=IDENTITY), patch.object(launcher,'ensure_helper',side_effect=launcher.LaunchError('fixture failure')), patch.object(launcher.webbrowser,'open') as browser:
            self.assertEqual(launcher.main(['--repo-root',str(HERE)]),1)
            browser.assert_not_called()


if __name__=='__main__':
    unittest.main(verbosity=2)
