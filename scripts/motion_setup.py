"""Check the CMU reference library. Only --fetch downloads a missing checkout."""
import argparse, os, shutil, subprocess, tempfile
from pathlib import Path

ROOT=Path(os.getenv("SAMIK_MOTION",Path.home()/"Documents/Codex/SamikMotion")).expanduser().resolve()
REMOTE="https://github.com/una-dinosauria/cmu-mocap.git"
PIN="09a07f54f3bbb58797325f009282d0b2048a2871"
COUNT=2548

def git(folder,*args):
    return subprocess.check_output(["git","-c","core.autocrlf=false",*args],cwd=folder,
        env={**os.environ,"GIT_TERMINAL_PROMPT":"0","GCM_INTERACTIVE":"never"},
        text=True,timeout=3600).strip()

def check(folder,strict=False):
    if not folder.is_dir():
        raise FileNotFoundError(f'Missing {folder}. Use --fetch only for authorized production setup.')
    if git(folder,'rev-parse','HEAD')!=PIN:
        raise ValueError('Different CMU revision. Existing files preserved.')
    paths=git(folder,'ls-tree','-r','--name-only',PIN,'data').splitlines()
    expected={p for p in paths if p.endswith('.bvh')}
    found={p.relative_to(folder).as_posix() for p in (folder/'data').rglob('*.bvh') if p.stat().st_size}
    if len(expected)!=COUNT or found!=expected or not (folder/'cmu-mocap-index-text.txt').is_file():
        raise ValueError('Incomplete or modified CMU inventory. Preserve existing files and use a clean SAMIK_MOTION.')
    if strict:
        if git(folder,'diff','--name-only',PIN,'--','data','cmu-mocap-index-text.txt'):
            raise ValueError('Changed motion files')
    return len(found)

def prepare(root,fetch=False):
    dst=root/'cmu'
    if os.path.lexists(dst) or not fetch:
        return check(dst)
    root.mkdir(exist_ok=True,parents=True)
    if shutil.disk_usage(root).free<6*1024**3:
        raise OSError('Reserve at least 6 GiB for the pinned motion checkout.')
    with tempfile.TemporaryDirectory(dir=root) as tmp:
        folder=Path(tmp)/'cmu'
        folder.mkdir()
        git(folder,'init','-q')
        git(folder,'remote','add','origin',REMOTE)
        git(folder,'fetch','-q','--depth=1','origin',PIN)
        if git(folder,'rev-parse','FETCH_HEAD')!=PIN:
            raise ValueError('Unexpected CMU revision')
        git(folder,'checkout','-q','--detach',PIN)
        count=check(folder,strict=True)
        if os.path.lexists(dst):
            raise FileExistsError(dst)
        folder.rename(dst)
    return count

if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--fetch',action='store_true')
    a=ap.parse_args()
    try:
        count=prepare(ROOT,a.fetch)
        print('CMU inventory',count,PIN,ROOT/'cmu')
    except (OSError,ValueError,subprocess.SubprocessError) as exc:
        raise SystemExit(str(exc))
