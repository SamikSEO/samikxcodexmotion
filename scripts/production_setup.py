"""Check or install Samik companions from the local, versioned bundle."""
from pathlib import Path
import argparse, hashlib, json, os, shutil, tempfile

ROOT = Path(__file__).resolve().parents[1]
PACK = ROOT / "assets" / "companions"
CORE = ("asset-forge", "blender-director", "continuity-director",
        "motion-director", "facial-director", "animation-inspector")
SOUND = ("earshot", "real-sound")

def locate(exe):
    if shutil.which(exe):
        return shutil.which(exe)
    home = Path.home()
    tools = home / "AppData/Local/CodexVideoTools"
    motion = Path(os.getenv("SAMIK_MOTION", home / "Documents/Codex/SamikMotion"))
    if exe == "blender":
        candidates = [Path(os.getenv("BLENDER_EXE", "/Applications/Blender.app/Contents/MacOS/Blender"))]
        candidates += sorted((Path(os.getenv("ProgramFiles", "C:/Program Files")) / "Blender Foundation").glob("Blender */blender.exe"), reverse=True)
        candidates.append(tools / "blender/blender.exe")
    elif exe == "rhubarb":
        candidates = list(motion.glob("Rhubarb*/rhubarb.exe"))
    elif exe == "earshot":
        candidates = [tools / "zelva-integrations/earshot/Scripts/earshot.exe"]
    else:
        candidates = [home / ".faceless-shorts/bin" / (exe + ".exe")]
    return next((str(f) for f in candidates if f.is_file()), None)

def payload(name, index):
    result = {}
    for item, digest in index[name].items():
        path = Path(item)
        if path.is_absolute() or path.drive or ".." in path.parts or "\\" in item:
            raise ValueError(item)
        data = (PACK / name / path).read_bytes().replace(b"\r\n", b"\n")
        if hashlib.sha256(data).hexdigest() != digest:
            raise ValueError("Bundle checksum failed for " + item)
        result[{"instructions.md": "SKILL.md", "LICENSE.txt": "LICENSE"}.get(item, item)] = data
    if ("name: " + name + "\n").encode() not in result["SKILL.md"].split(b"---")[1]:
        raise ValueError("Wrong skill name " + name)
    return result

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--install", action="store_true")
    ap.add_argument("--silent", action="store_true", help="Skip audio for a silent film")
    ap.add_argument("--alias-only", action="store_true")
    args = ap.parse_args()
    names = ("samikcodex",)
    if not args.alias_only:
        names += CORE + (() if args.silent else SOUND)
    index = json.loads((PACK / "index.json").read_text(encoding="utf8"))
    packages = {name: payload(name, index) for name in names}
    target = ROOT.parent
    if args.install and ROOT.name != "samikxcodexmotion":
        raise SystemExit("Install the main skill as <skills>/samikxcodexmotion first.")
    problems = []
    for name, files in packages.items():
        dst = target / name
        if os.path.lexists(dst):
            missing = [f for f in files if not (dst / f).is_file()]
            if missing:
                problems.append(f"{name} incomplete, preserved existing folder. Missing {missing}")
            else:
                print("PRESENT", dst)
        elif args.install:
            with tempfile.TemporaryDirectory(dir=target) as tmp:
                staged = Path(tmp) / name
                for rel, data in files.items():
                    f = staged / rel
                    f.parent.mkdir(parents=True, exist_ok=True)
                    f.write_bytes(data)
                if os.path.lexists(dst):
                    raise FileExistsError(dst)
                staged.rename(dst)
            print("INSTALLED", dst)
        else:
            problems.append("MISSING " + name)
    for problem in problems:
        print(problem)
    if not args.alias_only:
        for exe in ("blender", "ffmpeg", "ffprobe", "rhubarb", "earshot"):
            if args.silent and exe in ("rhubarb", "earshot"):
                continue
            print("TOOL", exe, locate(exe) or "unresolved, verify before use")
    return int(bool(problems))

if __name__ == "__main__":
    raise SystemExit(main())
