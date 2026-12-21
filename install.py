"""Install or verify SamikXCodexmotion for Claude Code and Codex. Python 3.10+."""
import argparse
import importlib.util
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

URL = "https://github.com/SamikSEO/samikxcodexmotion.git"
NAME = "samikxcodexmotion"


def git(folder, *args):
    return subprocess.check_output(["git", "-C", str(folder), *args],
                                   text=True).strip()


def skills_root(host):
    key = "CLAUDE_CONFIG_DIR" if host == "claude" else "CODEX_HOME"
    return Path(os.environ.get(key) or Path.home() / ("." + host)).expanduser() / "skills"


def check(folder, companions=False):
    text = (folder / "SKILL.md").read_text(encoding="utf8")
    if "name: " + NAME not in text.split("---", 2)[1]:
        raise SystemExit("Unexpected skill header")
    def run(script, *args, required=True):
        ret = subprocess.run([sys.executable, "-B", "-X", "utf8", script, *args],
                             cwd=folder)
        if ret.returncode and (required or ret.returncode != 1):
            raise SystemExit("Failed check: " + script)
        return ret.returncode
    run("scripts/studio_gate.py", "assets")
    run("assets/studio/shelf.py", "check")
    # Verify every companion digest even when optional sibling folders are absent.
    tools = folder / "scripts/production_setup.py"
    spec = importlib.util.spec_from_file_location("production_setup", tools)
    setup = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(setup)
    index = setup.json.loads((setup.PACK / "index.json").read_text(encoding="utf8"))
    for name in ("samikcodex", *setup.CORE, *setup.SOUND):
        setup.payload(name, index)
    if companions:
        run("scripts/production_setup.py", "--install")
    else:
        print("Verified bundled companions. Use --install-companions for sibling commands.")
        for exe in ("blender", "ffmpeg", "ffprobe", "rhubarb", "earshot"):
            print(exe, setup.locate(exe) or "unresolved")
    for module in ("numpy", "cv2", "PIL", "pydantic", "jsonschema", "librosa"):
        print(module, "detected" if importlib.util.find_spec(module) else "not found in this Python")


def install(root, update=False, companions=False, verify=False):
    root = root.expanduser().resolve()
    dst = root / NAME
    if os.path.lexists(dst):
        if dst.is_symlink() or dst.resolve() != dst or not dst.is_dir():
            raise SystemExit("Linked or invalid destination. Preserved existing path.")
        if verify:
            check(dst)
            return dst
        if not (dst / ".git").is_dir() or git(dst,"remote","get-url","origin") != URL:
            raise SystemExit("Existing unmanaged installation preserved. Use --check or a separate skills directory.")
        if update:
            if git(dst,"status","--porcelain") or git(dst,"branch","--show-current") != "main":
                raise SystemExit("Preserved local changes or non-main branch.")
            git(dst,"fetch","origin","main")
            if git(dst,"merge-base","HEAD","FETCH_HEAD") != git(dst,"rev-parse","HEAD"):
                raise SystemExit("Local commits detected. Resolve manually.")
            git(dst,"merge","--ff-only","FETCH_HEAD")
        check(dst, companions)
    else:
        if verify:
            raise SystemExit("No skill found at " + str(dst))
        root.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(dir=root.parent) as tmp:
            staged = Path(tmp) / NAME
            subprocess.run(["git","clone","--branch","main","--single-branch",
                            "--depth","1",URL,str(staged)],check=True)
            check(staged)
            if os.path.lexists(dst):
                raise FileExistsError(dst)
            staged.rename(dst)
        if companions:
            subprocess.run([sys.executable,"-B","-X","utf8","scripts/production_setup.py",
                            "--install"],cwd=dst,check=True)
    print("Verified",git(dst,"rev-parse","HEAD"))
    return dst


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--host",choices=("claude","codex"))
    p.add_argument("--skills-dir",type=Path,help="Override the parent skills directory")
    p.add_argument("--update",action="store_true")
    p.add_argument("--check",action="store_true",help="Check an existing installation only")
    p.add_argument("--install-companions",action="store_true")
    args = p.parse_args()
    if args.check and (args.update or args.install_companions):
        p.error("--check is read-only")
    if sys.version_info < (3,10) or (not args.check and not shutil.which("git")):
        p.error("Use Python 3.10+ and Git")
    host = args.host
    if not host:
        hints = [n for n,k in (("claude","CLAUDECODE"),("codex","CODEX_THREAD_ID")) if os.getenv(k)]
        if len(hints)!=1:
            p.error("Specify --host claude or --host codex")
        host = hints[0]
    dst = install(args.skills_dir or skills_root(host), args.update,
                  args.install_companions, args.check)
    print("Default edition: Studio. Files verified at",dst)
    print("Film delivery remains on HOLD until scripts/studio_gate.py release passes.")
    print("Invoke in a new local session:",("/" if host=="claude" else "$")+NAME)
    print("Host invocation and rendering capability require separate validation.")

if __name__ == "__main__":
    sys.dont_write_bytecode = True
    main()
