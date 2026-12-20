"""Verify or copy an editable cast master. Never starts a renderer."""
import argparse, hashlib, json, shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / 'assets/acting/portraits'
CAST = json.loads((ROOT / 'index.json').read_text(encoding='utf8'))

def verified(actor):
    if actor not in CAST:
        raise ValueError(actor)
    src = ROOT / (actor + '.blend')
    if hashlib.sha256(src.read_bytes()).hexdigest() != CAST[actor]['sha256']:
        raise ValueError('Restore the pinned master for ' + actor)
    return src

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--actor', choices=CAST)
    ap.add_argument('--copy', type=Path, metavar='NEW_FOLDER')
    args = ap.parse_args()
    if args.copy and not args.actor:
        ap.error('Name one actor for a working copy')
    for n in ([args.actor] if args.actor else CAST):
        src = verified(n)
        print(n, CAST[n]['collection'], CAST[n]['role'], CAST[n]['habit'])
        if args.copy:
            args.copy.mkdir(exist_ok=False,parents=True)
            shutil.copyfile(src, args.copy / src.name)

if __name__ == '__main__':
    main()
