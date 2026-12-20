"""Verify the approved master, reproduce it exactly or prepare a fresh editable project."""
import argparse, hashlib, json, os, shutil, zipfile
from pathlib import Path

def library():
    return Path(os.environ.get('SAMIK_CINEMATIC_DIR') or Path.home()/'Documents/Codex/SamikXCodexmotion-References/Cinematic-Edition')

def manifest():
    return json.loads((Path(__file__).resolve().parents[1]/'references/cinematic/manifest.json').read_text(encoding='utf-8'))

def verify(path, digest):
    h = hashlib.sha256()
    with path.open('rb') as fp:
        for chunk in iter(lambda: fp.read(1048576), b''):
            h.update(chunk)
    if h.hexdigest() != digest:
        raise SystemExit(f'Wrong or damaged file: {path}')
    return path

if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    group = p.add_mutually_exclusive_group()
    group.add_argument('--exact', type=Path, help='new directory for an exact master copy')
    group.add_argument('--project', type=Path, help='new directory for the editable Blender package')
    a = p.parse_args()
    data = manifest()
    for name, digest in data['files'].items():
        verify(library()/name, digest)
    print('Verified Cinematic Edition master, subtitles and Blender archive')
    dst = a.exact or a.project
    if dst:
        dst.mkdir(parents=True,exist_ok=False)
        for name, digest in data['files'].items():
            src = library()/name
            if a.exact and src.suffix in ('.mp4','.srt'):
                verify(Path(shutil.copyfile(src,dst/name)),digest)
            if a.project and src.suffix=='.zip':
                with zipfile.ZipFile(src) as z:
                    if any(Path(n).name!=n or n in ('.','..') for n in z.namelist()):
                        raise SystemExit('Unexpected archive entry')
                    z.extractall(dst)
        print('Ready',dst)
