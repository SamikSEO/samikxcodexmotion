"""Recoverable serial Studio ink rendering. Only run after production authorization."""
import argparse
from contextlib import contextmanager
import json
import math
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import time

from render_schedule import GIB, available_ram, schedule
from studio_gate import HERE, need, digest, fingerprint, tools, validate


def read(path):
    return json.loads(path.read_text('utf-8-sig'))


def atomic(path, data):
    with tempfile.NamedTemporaryFile('w', dir=path.parent, delete=False, encoding='utf8') as f:
        json.dump(data, f, allow_nan=False)
        f.flush()
        os.fsync(f.fileno())
    os.replace(f.name, path)


@contextmanager
def exclusive(root):
    # An OS lock is released even if the coordinator crashes.
    with (root/'queue.lock').open('a+b') as f:
        if os.name == 'nt':
            import msvcrt
            f.seek(0)
            msvcrt.locking(f.fileno(), msvcrt.LK_NBLCK, 1)
        else:
            import fcntl
            fcntl.flock(f, fcntl.LOCK_EX | fcntl.LOCK_NB)
        yield


def layout(job, key):
    return job.parent/'.studio-renders'/key


def valid_meta(row):
    def vector(v, n):
        return isinstance(v, list) and len(v) == n and all(
            type(x) in (int, float) and math.isfinite(x) for x in v)
    return (isinstance(row, dict) and vector(row.get('cam'), 41)
            and isinstance(row.get('lights'), list)
            and all(vector(light, 3) for light in row['lights']))


def raw(root, n):
    return root/'images'/f'{n:04d}.raw'


def record(root, n, size, key):
    try:
        file = raw(root, n)
        row = read(root/'checks'/f'{n}.json')
        checksum = row.pop('checksum')
        if (row['frame'] == n and row['job'] == key and fingerprint(row) == checksum
                and valid_meta(row['meta']) and file.stat().st_size == size
                and digest(file) == row['sha256']):
            return row
    except (OSError, ValueError, KeyError, TypeError, AttributeError, OverflowError):
        pass
    return None


def scan(root, job, key):
    size = job['width']*job['height']*4
    return {n: record(root, n, size, key) for n in range(1, job['frames']+1)}


def manifest(rows):
    need(all(rows.values()), 'Missing or damaged frame. Resume the queue.')
    return {str(n): row['meta'] for n, row in rows.items()}


def verify_complete(root, job, key):
    rows = scan(root, job, key)
    need(manifest(rows) == read(root/'images.json') and
         fingerprint(rows) == read(root/'complete.json')['frames'],
         'Staging evidence changed. Resume the queue.')
    return fingerprint(rows)


def commit_batch(root, stage, first, last, size, key):
    meta = read(stage/'images.json')
    pending = []
    for n in range(first, last+1):
        file = raw(stage, n)
        need(file.stat().st_size == size and valid_meta(meta.get(str(n))),
             f'Invalid raw frame or camera/light record {n}')
        row = dict(frame=n, job=key, sha256=digest(file), meta=meta[str(n)])
        pending.append((n, row))
    for n, row in pending:
        os.replace(raw(stage, n), raw(root, n))
        atomic(root/'checks'/f'{n}.json', dict(row, checksum=fingerprint(row)))


def run_queue(root, job, key, worker, verify, peak=0, seconds=None, wait=0, retries=3):
    """Each worker owns a fresh staging directory. Never publish partial batches."""
    for name in ('images','checks'):
        (root/name).mkdir(exist_ok=True)
    rows = scan(root, job, key)
    missing = [n for n, row in rows.items() if not row]
    size = job['width']*job['height']*4
    failures, cap, limit = 0, job['frames'], None
    while missing:
        first = missing[0]
        ram = available_ram()
        free = shutil.disk_usage(root).free
        need(free >= len(missing)*size+2*GIB, 'Insufficient staging space. Resume later.')
        need(ram is not None, 'No available RAM measurement. Resume later.')
        floor = max(2*GIB, peak+GIB)
        if ram < floor:
            if limit is None:
                limit = time.monotonic()+wait
            left = limit-time.monotonic()
            need(left > 0, f'RAM hold at frame {first}. Need {floor/GIB:.2f} GiB available.')
            time.sleep(min(10, left))
            continue
        limit = None
        plan = schedule(1, len(missing), os.cpu_count() or 1, ram, free,
                        job['width'], job['height'], job['fps'], seconds)
        need(not plan['holds'], str(plan['holds']))
        batch = min(cap, plan['batches'][0][1])
        if ram-floor < GIB:
            batch = 1
        last = first
        for n in missing[1:batch]:
            if n != last+1:
                break
            last = n
        threads = max(1, plan['blender_threads']//(2**failures))
        print(f'Frames {first}-{last}, threads {threads}, available {ram/GIB:.2f} GiB', flush=True)
        verify()
        started = time.monotonic()
        with tempfile.TemporaryDirectory(dir=root, prefix='attempt-') as tmp:
            stage = Path(tmp)
            try:
                low = worker(stage, first, last, threads)
                verify()
                commit_batch(root, stage, first, last, size, key)
            except (subprocess.SubprocessError, OSError, ValueError) as exc:
                failures += 1
                cap = max(1, (last-first+1)//2)
                print('Failed batch', exc, file=sys.stderr)
                if failures > retries:
                    raise
                continue
        failures = 0
        if low is not None:
            peak = max(peak, ram-low)
        count = last-first+1
        elapsed = time.monotonic()-started
        if elapsed > 0:
            seconds = max(seconds or 0, elapsed/count)
        del missing[:count]
    verify()
    rows = scan(root, job, key)
    atomic(root/'images.json', manifest(rows))
    atomic(root/'complete.json', dict(frames=fingerprint(rows)))


def execute(job, receipt, args):
    config = read(job)
    validate(config)
    evidence = receipt['evidence']
    key = fingerprint(evidence)
    need(config.get('ink_queue') is True and config == evidence['job'] and
         receipt['status'] == 'SCENE CHECKED' and key == receipt['fingerprint'],
         'Use a matching Studio ink_queue preflight receipt')
    need(evidence['policy'].get('render_queue.py') == digest(HERE/'render_queue.py'),
         'Preflight does not cover this queue version')
    paths, versions = tools()
    paths['blender'] = str(Path(shutil.which(str(paths['blender'])) or paths['blender']).resolve(strict=True))
    if 'rhubarb_sha256' in evidence['tools']:
        from dialogue_check import locate
        versions['rhubarb_sha256'] = digest(locate())
    need(versions == evidence['tools'], 'Tool versions changed')
    base = job.parent
    inputs = {'scene': (base/config['scene']).resolve(strict=True)}
    inputs.update({f'dependency{i}': base/p for i,p in enumerate(config['dependencies'])})
    inputs.update({str(i): base/s['reference'] for i,s in enumerate(config['shots'])})
    required = ('render_scene.py','ink.dll','images.json')
    for name in required:
        need(name in config['dependencies'], 'Missing pinned ink dependency '+name)

    from cinematic import portable
    import hashlib, zipfile
    with zipfile.ZipFile(portable()) as archive:
        bundled = hashlib.sha256(archive.read('render_scene.py')).hexdigest()
    if digest(base/'render_scene.py') == bundled:
        need((config['width'], config['height'], config['fps']) == (1080,1920,24)
             and config['frames'] <= 1560, 'Use an approved matching ink adapter. Never downscale.')

    def verify():
        need(read(job) == config and not (base/config['candidate']).exists(),
             'Job changed or candidate already exists')
        need({k:digest(v) for k,v in inputs.items()} == evidence['inputs'],
             'Production input changed. Use fresh preflight.')
        need(all(digest(HERE/name) == sha for name,sha in evidence['policy'].items()),
             'Studio tools changed. Use fresh preflight.')

    verify()
    seed = read(base/'images.json')
    need(all(valid_meta(seed.get(str(n))) for n in range(1, config['frames']+1)),
         'Incomplete camera or lighting seed')
    root = layout(job, key)
    root.mkdir(parents=True, exist_ok=True)

    def worker(stage, first, last, threads):
        for name in required:
            shutil.copyfile(base/name, stage/name)
            idx = config['dependencies'].index(name)
            need(digest(stage/name) == evidence['inputs'][f'dependency{idx}'], 'Staging mismatch')
        cmd = [paths['blender'], '-b', '--factory-startup', '--disable-autoexec', inputs['scene'],
               '-t', str(threads), '--python-exit-code', '1', '-P', stage/'render_scene.py',
               '--', str(first), str(last)]
        low = None
        with subprocess.Popen(cmd, cwd=stage) as proc:
            try:
                while proc.poll() is None:
                    ram = available_ram()
                    if ram is not None:
                        low = ram if low is None else min(low, ram)
                    try:
                        proc.wait(timeout=1)
                    except subprocess.TimeoutExpired:
                        continue
            except BaseException:
                proc.kill()
                raise
            if proc.returncode:
                raise subprocess.CalledProcessError(proc.returncode, cmd)
        return low

    with exclusive(root):
        verify()
        run_queue(root, config, key, worker, verify, int(args.peak_gib*GIB),
                  args.seconds_per_frame, args.wait_seconds)
    print('Staged frames only. Inspect before finishing.', root)


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('job', type=Path)
    ap.add_argument('--receipt', type=Path, required=True)
    ap.add_argument('--peak-gib', type=float, default=0)
    ap.add_argument('--seconds-per-frame', type=float)
    ap.add_argument('--wait-seconds', type=int, default=300)
    args = ap.parse_args()
    try:
        need(math.isfinite(args.peak_gib) and args.peak_gib >= 0 and args.wait_seconds >= 0 and
             (args.seconds_per_frame is None or math.isfinite(args.seconds_per_frame)
              and args.seconds_per_frame > 0), 'Invalid scheduling limits')
        execute(args.job.resolve(strict=True), read(args.receipt), args)
    except Exception as exc:
        sys.exit('HOLD: '+str(exc))
