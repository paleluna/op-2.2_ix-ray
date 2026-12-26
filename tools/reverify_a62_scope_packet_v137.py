#!/usr/bin/env python3
"""Read-only A62b v137 native fixture verifier, corrected client ABI.

The sealed historical verifier is immutable. Reuse its exact assertions with
only the two width/offset corrections and portable input paths. Actual save
fixture verification is Windows-only (the exact existing lzo2.dll is needed).
"""
from pathlib import Path
import argparse, contextlib, hashlib, io, json, os, re, sys

OLD_SHA = '7c595b0c665be3b7a7ca658a5ec7e6833acb23d8069fc757a64f508ba3859253'
CORRECTED_SHA = 'e195fda98d1142a8d60c9d097b62fff22319e8931ec60bbc035ffd42e9360c72'
SEED_SHA = 'b87201bc93a21386109e525d2ee365c5f40676b21af4b07ae16f3be3fb890634'
LZO_SHA = '98d9c51e17402c8b0c04b91d0879915f92fc4f15bb6f9dade1c666f8153eec8b'
OLD = b"addon_offset=p.p+5;pk,ch,sc,ad,at,ct=p.take('HHBBBB')"
NEW = b"addon_offset=p.p+7;pk,ch,sc,ad,at,ct=p.take('HiBBBB')"
HISTORICAL = Path('pending-candidates/wave28-a62b-addon-lifecycle/verify_addon_save.py')

def sha(data):
    return hashlib.sha256(data).hexdigest()

def require(ok, message):
    if not ok:
        raise ValueError(message)

def exact_correction(raw):
    require(sha(raw) == OLD_SHA, 'historical source hash differs; no automatic migration')
    require(raw.count(OLD) == 1 and raw.count(NEW) == 0, 'old ABI row differs')
    after = raw.replace(OLD, NEW, 1)
    require(sha(after) == CORRECTED_SHA and after.replace(NEW, OLD, 1) == raw,
            'corrected source or inverse differs')
    return after

def portable_source(raw, repo, app, seed, lzo):
    src = exact_correction(raw).decode('utf-8')
    rebind = {
        'R=pathlib.Path(__file__).resolve().parents[2]': f'R=pathlib.Path({str(repo)!r})',
        "APP=D/'_appdata_ixray_wave28_addonprobe_a62b'": f'APP=pathlib.Path({str(app)!r})',
        "SEED=D/'_appdata_ixray_wave24_caveprobe_a25/savedgames/cave_probe_seed.scop'": f'SEED=pathlib.Path({str(seed)!r})',
        "LZO=D/'bin_ixray_wave27b_script_dialog_stop_candidate_a01/lzo2.dll'": f'LZO=pathlib.Path({str(lzo)!r})',
    }
    for old, new in rebind.items():
        require(src.count(old) == 1, 'historical path assignment differs')
        src = src.replace(old, new, 1)
    return src

def verify(repo, app, seed, lzo, phase, attached_sha=None, final_sha=None, new_id=None):
    require(sys.flags.optimize == 0, 'do not run this assertion-based verifier with -O')
    require(os.name == 'nt', 'actual fixture verification requires Windows x64')
    repo, app, seed, lzo = [Path(p).resolve(strict=True) for p in (repo, app, seed, lzo)]
    require(repo.is_dir() and app.is_dir() and seed.is_file() and lzo.is_file(), 'invalid input paths')
    require(sha(seed.read_bytes()) == SEED_SHA, 'wrong exact original fixture seed')
    require(sha(lzo.read_bytes()) == LZO_SHA, 'wrong audited native lzo2.dll')
    require(phase in ('seed', 'attach', 'cold'), 'unknown verification phase')
    if phase != 'seed':
        require(isinstance(attached_sha, str) and re.fullmatch('[a-f0-9]{64}', attached_sha), 'expected attached save SHA required')
    if phase == 'cold':
        require(isinstance(final_sha, str) and re.fullmatch('[a-f0-9]{64}', final_sha) and isinstance(new_id, int) and 0 < new_id < 65535,
                'cold requires exact expected final save SHA and observed new generation ID')
    p = repo / HISTORICAL
    source = portable_source(p.read_bytes(), repo, app, seed, lzo)
    args = [str(p)]
    if phase == 'seed':
        args += ['--seed-only']
    elif phase == 'attach':
        args += ['--attach-only', '--expected-attached-sha', attached_sha]
    else:
        args += ['--expected-attached-sha', attached_sha, '--expected-final-sha', final_sha, '--expected-new-id', str(new_id)]
    env = {'__name__': 'a62_v137_corrected_readonly', '__file__': str(p)}
    buf, previous = io.StringIO(), sys.argv
    try:
        sys.argv = args
        with contextlib.redirect_stdout(buf):
            exec(compile(source, str(p), 'exec'), env)
            env['main']()
    finally:
        sys.argv = previous
    result = json.loads(buf.getvalue())
    expected = {'seed':'A62B_ACTUAL_GENUINE_PRECOLLECTION_BASELINE_PASS',
                'attach':'A62B_ACTUAL_NATIVE_ATTACH_PACKET_PASS',
                'cold':'A62B_ACTUAL_NATIVE_ATTACH_COLD_DETACH_PACKET_PASS'}[phase]
    require(result['status'] == expected, 'corrected raw fixture verifier did not pass requested phase')
    return {**result, 'historical_raw_verifier_sha256': OLD_SHA,
            'corrected_raw_verifier_sha256': CORRECTED_SHA,
            'source_only_abi_correction': True,
            'scope': 'Archived native packet/custody only; separate native runtime evidence and review required.'}

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--repo-root', type=Path, default=Path(__file__).resolve().parents[1])
    p.add_argument('--app-dir', type=Path, required=True)
    p.add_argument('--seed', type=Path, required=True)
    p.add_argument('--lzo-dll', type=Path, required=True)
    p.add_argument('--phase', choices=('seed', 'attach', 'cold'), required=True)
    p.add_argument('--expected-attached-sha')
    p.add_argument('--expected-final-sha')
    p.add_argument('--expected-new-id', type=int)
    x = p.parse_args()
    print(json.dumps(verify(x.repo_root, x.app_dir, x.seed, x.lzo_dll, x.phase,
                            x.expected_attached_sha, x.expected_final_sha, x.expected_new_id), indent=2))

if __name__ == '__main__':
    main()
