"""Read-only dependency planner. No installer, network call, render or approval."""
import argparse
import json
import platform
import shutil
import sys

from integrate import ALL, ROOT, present
from production_setup import locate

# The operator still has to verify functional parity on the actual shot.
ROUTES = {
    "lemo": ("catalogue", "original-direction"),
    "shots": ("shot-map", "original-blocking"),
    "opus": ("shot-map", "original-direction"),
    "ae": ("blender-compositor", "natron"),
    "shaders": ("three-shader", "blender-nodes"),
    "montage": ("blender-vse", "ffmpeg-edit"),
    "flow": ("approved-sheets", "image-tool", "blender-lookdev"),
    "rokoko": ("blender-retarget", "manual-body"),
    "mediapipe": ("manual-face-body",),
    "rhubarb": ("manual-visemes",),
    "spark": ("native-set", "licensed-scan"),
    "physics": ("baked-physics", "manual-contacts"),
    "finish": ("three-passes", "blender-compositor"),
    "paint": ("original-paint", "grease-pencil"),
    "beats": ("waveform-cues", "manual-cues"),
    "earshot": ("licensed-foley", "recorded-foley"),
    "mpfb": ("approved-rig", "custom-rig"),
    "freemocap": ("mediapipe", "manual-body"),
    "blender": ("approved-3d-host",),
    "ffmpeg": ("blender-encode",),
}
BLENDER = set(("blender-compositor blender-nodes blender-vse blender-lookdev "
               "blender-retarget native-set baked-physics grease-pencil custom-rig "
               "blender-encode").split())
PROVIDERS = {k: "blender" for k in BLENDER}
PROVIDERS.update({"ffmpeg-edit": "ffmpeg", "three-shader": "three",
                  "three-passes": "three", "waveform-cues": "ffmpeg"})
MANUAL = {"original-direction", "original-blocking", "manual-cues"}
for route in ("manual-body", "manual-face-body", "manual-visemes", "manual-contacts",
              "grease-pencil", "custom-rig"):
    PROVIDERS[route] = "blender"
OPTIONS = set(ROUTES) | set(PROVIDERS.values()) | {x for row in ROUTES.values() for x in row}

def probe(name):
    if name == "catalogue":
        return len(json.loads((ROOT/"assets/lemo/catalogue.json").read_bytes())) == 99
    if name == "shot-map":
        return (ROOT/"references/cinematic/shots.csv").is_file()
    if name == "ae":
        # MCP files alone cannot establish a working host and bridge.
        return False
    if name in ALL:
        return present(name)
    if name in ("blender", "ffmpeg", "rhubarb", "earshot"):
        return bool(locate(name))
    if name == "natron":
        return bool(shutil.which("NatronRenderer"))
    return name in MANUAL

def plan(needs, blocked=(), confirmed=(), locked=(), discover=probe):
    blocked, confirmed, locked = map(set, (blocked, confirmed, locked))
    def forbidden(name):
        return name in blocked or PROVIDERS.get(name) in blocked
    def status(name):
        if forbidden(name):
            return "excluded"
        if name in confirmed:
            return "tested"
        key = PROVIDERS.get(name, name)
        try:
            return "candidate" if key in confirmed or discover(key) else "unresolved"
        except (OSError, ValueError, KeyError):
            return "unresolved"
    rows = []
    for need in dict.fromkeys(needs):
        options = [need] + ([] if need in locked else list(ROUTES[need]))
        checks = {n: status(n) for n in options}
        eligible = [n for n in options if checks[n] != "excluded"]
        choice = next((n for n in eligible if checks[n] in ("tested","candidate")), None)
        rows.append(dict(need=need, options=checks, selected=choice,
                         action="test-on-shot" if choice else "resolve-or-hold",
                         investigate=[PROVIDERS.get(n,n) for n in eligible
                                      if checks[n]=="unresolved"]))
    return {"system": platform.system(), "cpu": platform.machine(),
            "python": platform.python_version(), "routes": rows,
            "final_quality": "HOLD pending shot evidence and existing acceptance tests"}

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("needs", nargs="+", choices=sorted(ROUTES))
    ap.add_argument("--block", action="append", default=[], choices=sorted(OPTIONS),
                    help="Unusable, forbidden, failed or inappropriate option. Repeat as needed.")
    ap.add_argument("--tested", action="append", default=[], choices=sorted(OPTIONS),
                    help="A functional test already passed for this job.")
    ap.add_argument("--lock", action="append", default=[], choices=sorted(ROUTES),
                    help="Exact provider or native deliverable required. No substitution.")
    args = ap.parse_args()
    result = plan(args.needs, args.block, args.tested, args.lock)
    print(json.dumps(result, indent=2))
    return 2 if any(r["selected"] is None for r in result["routes"]) else 0

if __name__ == "__main__":
    sys.exit(main())
