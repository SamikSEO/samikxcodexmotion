"""Make contact sheets for visual review of a constant-rate local render."""
import argparse
import math
from pathlib import Path

import cv2
import numpy as np


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("movie", type=Path)
    p.add_argument("output", type=Path, help="New PNG path")
    p.add_argument("centers", type=int, nargs="+", help="Zero-based frame numbers")
    p.add_argument("--radius", type=int, default=2)
    p.add_argument("--step", type=int, default=1)
    p.add_argument("--width", type=int, default=180)
    args = p.parse_args()
    if args.output.exists() or args.output.suffix.lower() != ".png":
        p.error("Choose a new PNG path")
    if not (1 <= args.radius <= 8 and 1 <= args.step and 80 <= args.width <= 480):
        p.error("Use radius 1..8, positive step and width 80..480")
    if not args.movie.is_file() or min(args.centers) < 0:
        p.error("Supply a local video file and nonnegative frame indices")
    rows = [[n + delta * args.step for delta in range(-args.radius, args.radius + 1)]
            for n in args.centers]
    wanted = {f for row in rows for f in row if f >= 0}
    video = cv2.VideoCapture(str(args.movie))
    tiles = {}
    try:
        fps = video.get(cv2.CAP_PROP_FPS)
        if not video.isOpened() or not math.isfinite(fps) or fps <= 0:
            p.error("Cannot open video or determine fps")
        for f in range(max(wanted) + 1):
            if not video.grab():
                break
            if f not in wanted:
                continue
            ok, frame = video.retrieve()
            if not ok:
                p.error(f"Cannot decode frame {f}")
            w = args.width
            h = max(1, round(w * frame.shape[0] / frame.shape[1]))
            if len(rows)*len(rows[0])*w*(h+28) > 32_000_000:
                p.error("Split the review into smaller sets of frames")
            tiles[f] = cv2.resize(frame, (w, h), interpolation=cv2.INTER_AREA)
    finally:
        video.release()
    if any(f not in tiles for f in args.centers):
        p.error("Center beyond the last readable frame")
    result = np.full((len(rows) * (h+28), len(rows[0])*w, 3), 22, dtype=np.uint8)
    for i, row in enumerate(rows):
        for j, f in enumerate(row):
            x, y = j*w, i*(h+28)
            if f in tiles:
                result[y:y+h, x:x+w] = tiles[f]
            label = f"F{f}   {f/fps:.3f}s" if f in tiles else "outside clip"
            color = (80, 200, 255) if j == args.radius else (225, 225, 225)
            cv2.putText(result, label, (x+3, y+h+19), cv2.FONT_HERSHEY_SIMPLEX,
                        min(.45, w/340), color, 1, cv2.LINE_AA)
    ok, png = cv2.imencode(".png", result)
    if not ok:
        p.error("PNG encoding failed")
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("xb") as target:
        target.write(png.tobytes())
    print(f"Saved {len(rows)} rows at {fps:g} fps. Review the poses visually.")


if __name__ == "__main__":
    main()
