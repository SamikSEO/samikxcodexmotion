"""Verify the portable production source or an existing exact master."""
import argparse, hashlib, json, os, shutil, zipfile
from pathlib import Path

REF=Path(__file__).resolve().parents[1]/'references/cinematic'

def library():
    return Path(os.environ.get('SAMIK_CINEMATIC_DIR') or Path.home()/'Documents/Codex/SamikXCodexmotion-References/Cinematic-Edition')

def manifest():
    return json.loads((REF/'manifest.json').read_text(encoding='utf-8'))

def verify(path, digest):
    h=hashlib.sha256()
    with path.open('rb') as fp:
        for chunk in iter(lambda: fp.read(1048576), b''):
            h.update(chunk)
    if h.hexdigest()!=digest:
        raise SystemExit(f'Wrong or damaged file: {path}')
    return path

def portable():
    doc=json.loads((REF/'portable.json').read_bytes())
    if doc['source']!=manifest()['files']:
        raise SystemExit('Reference package is for a different master')
    archive=verify(REF/'portable.zip',doc['sha256'])
    with zipfile.ZipFile(archive) as z:
        required={'Flame.blend','score65.wav','Flame.srt','ink.c','render_scene.py','images.json','finish.py','export.py',*doc['frames']}
        if not required.issubset(z.namelist()):
            raise SystemExit('Incomplete production source')
    return archive

def extract(src,dst):
    with zipfile.ZipFile(src) as z:
        for n in z.namelist():
            if not n or Path(n).name!=n or n in ('.','..') or any(c in n for c in ('/', '\\', ':')):
                raise SystemExit('Unexpected archive entry')
        dst.mkdir(parents=True,exist_ok=False)
        z.extractall(dst)

def main():
    p=argparse.ArgumentParser(description=__doc__)
    group=p.add_mutually_exclusive_group()
    group.add_argument('--exact', type=Path, help='Copy the externally supplied original MP4 and SRT')
    group.add_argument('--project',type=Path,help='Fresh copy of the editable project')
    p.add_argument('--portable',action='store_true',help='Prefer bundled source over local original')
    a=p.parse_args()
    files=manifest()['files']
    full=all((library()/n).is_file() for n in files)
    if a.exact:
        if a.portable or not full:
            raise SystemExit('Exact reproduction needs the separate original files. No approximation produced.')
    if a.portable or not full:
        src=portable()
        print('Verified portable Blender project, cast, soundtrack, subtitles and reference frames. Original MP4 excluded.')
    else:
        for name,digest in files.items():
            verify(library()/name,digest)
        src=next(library()/n for n in files if n.endswith('.zip'))
        print('Verified original MP4, subtitles and Blender project')
    if a.project:
        extract(src,a.project)
        print('Ready',a.project)
    elif a.exact:
        a.exact.mkdir(parents=True,exist_ok=False)
        for n,h in files.items():
            if n.endswith(('.mp4','.srt')):
                verify(Path(shutil.copyfile(library()/n,a.exact/n)),h)

if __name__=='__main__':
    main()
