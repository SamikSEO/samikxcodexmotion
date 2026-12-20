"""Select and provision Samik production integrations. Python 3.10+."""
from pathlib import Path
import argparse, json, os, re, shutil, subprocess, sys, tempfile

ROOT = Path(__file__).resolve().parents[1]
HOME = Path(os.getenv("ZELVA_TOOLS", Path.home() / ("AppData/Local/CodexVideoTools/zelva-integrations" if sys.platform == "win32" else ".local/share/SamikStudio/tools"))).expanduser().resolve()
PINS = json.loads((ROOT/"references/integration-sources.json").read_text("utf8"))
SOURCES = {k.split("/")[1]: (k,v) for k,v in PINS.items()}
REPOS = {
    "lemo": ("lemo-opuscar","styles/*/style.json"),
    "shots": ("video-shotcraft","references/shots/*/*.md"),
    "opus": ("awesome-opus5-5-videos","data/videos.json"),
    "shaders": ("lygia","color/contrast.glsl"),
    "paint": ("ClaudeAnimationBase","ANIMATION_GUIDE.md"),
    "ae": ("after-effects-mcp","build/index.js"),
    "montage": ("OpenMontage","pipeline_defs/*.yaml")
}
WEB = {"spark":"@sparkjsdev/spark", "physics":"@react-three/rapier", "finish":"@react-three/postprocessing"}
ALL = [*REPOS,*WEB,"beats"]
def run(args, cwd, capture=False):
    p = subprocess.run([str(x) for x in args], cwd=cwd, check=True, text=True,
        env={**os.environ, "GIT_TERMINAL_PROMPT":"0","GCM_INTERACTIVE":"never"},
        stdout=subprocess.PIPE if capture else None, timeout=900)
    return p.stdout.strip() if capture else None

def checkout(folder, name):
    repo, rev = SOURCES[name]
    if not re.fullmatch("[0-9a-f]{40}",rev) or not re.fullmatch(r"[\w.-]+/[\w.-]+",repo):
        raise ValueError("Invalid source pin")
    def git(*args, capture=False):
        return run(["git",*args],folder,capture)
    git("init","-q")
    git("remote","add","origin","https://github.com/"+repo+".git")
    if name == "lemo-opuscar":
        git("config","remote.origin.promisor","true")
        git("config","remote.origin.partialclonefilter","blob:none")
        git("sparse-checkout","set","--no-cone","/styles/*/style.json","/styles/*/poster.jpg",
            "/styles/*/demo/CREDITS","/LICENSE","/REUSE.toml","/LICENSES/*","/DIRECTOR.md","/styles/*/STYLE.md")
    git("fetch","-q","--depth=1",*(["--filter=blob:none"] if name=="lemo-opuscar" else []),"origin",rev)
    if git("rev-parse","FETCH_HEAD",capture=True)!=rev:
        raise ValueError("Source revision mismatch")
    git("checkout","-q","--detach",rev)

def npm(folder):
    cli = HOME/"npm/bin/npm-cli.js"
    cmd = ["node",cli] if cli.is_file() else [shutil.which("npm") or "npm"]
    run([*cmd,"ci","--include=dev","--ignore-scripts","--no-fund","--no-audit"],folder)

def python(env):
    return env/("Scripts/python.exe" if os.name=="nt" else "bin/python")

def dependencies(env, packages):
    if os.path.lexists(env):
        raise FileExistsError(f"Existing environment needs review: {env}")
    uv=shutil.which("uv")
    if uv:
        run([uv,"venv","--python","3.11",env],HOME)
        run([uv,"pip","install","--python",python(env),*packages],HOME)
    else:
        run([sys.executable,"-m","venv",env],HOME)
        run([python(env),"-m","pip","install",*packages],HOME)

def site(env, package):
    return any(env.glob("lib/python*/site-packages/"+package)) or (env/"Lib/site-packages"/package).is_dir()

def present(tool):
    if tool in WEB:
        p=HOME/"web"
        return (p/"studio.mjs").is_file() and all((p/"node_modules"/n/"package.json").is_file() for n in WEB.values())
    if tool=="beats":
        return python(HOME/"audio").is_file() and site(HOME/"audio","librosa")
    name, pattern=REPOS[tool]
    p=HOME/name
    if not any(p.glob(pattern)):
        return False
    if tool=="lemo":
        return all((p/f).is_file() for f in ["LICENSE","REUSE.toml"]) and len(list(p.glob("styles/*/style.json")))>=99
    if tool=="paint":
        return all((p/"node_modules"/n/"package.json").is_file() for n in ("p5","p5.brush","puppeteer-core"))
    if tool=="montage":
        return python(HOME/"montage-env").is_file() and site(HOME/"montage-env","yaml") and (p/"remotion-composer/node_modules/remotion/package.json").is_file()
    return True

def install(tool):
    HOME.mkdir(parents=True,exist_ok=True)
    if tool=="beats":
        dependencies(HOME/"audio",["librosa==1.0.1"])
        return
    name="web" if tool in WEB else REPOS[tool][0]
    path=HOME/name
    if os.path.lexists(path):
        raise FileExistsError(f"Preserved partial installation {path}. Repair or set ZELVA_TOOLS to a new folder.")
    with tempfile.TemporaryDirectory(dir=HOME) as tmp:
        work=Path(tmp)/name
        work.mkdir()
        if tool in WEB:
            for file in ("package.json","package-lock.json","studio.mjs","check.mjs"):
                shutil.copyfile(ROOT/"assets/web-runtime"/file,work/file)
            npm(work)
        else:
            checkout(work,name)
            if tool in ("ae","paint"):
                npm(work)
            if tool=="ae":
                run(["node","-e","require('esbuild').buildSync({entryPoints:['src/index.ts'],bundle:true,platform:'node',format:'esm',outfile:'build/index.js',packages:'external'})"],work)
                shutil.copytree(work/"src/scripts",work/"build/scripts",dirs_exist_ok=True)
            if tool=="montage":
                npm(work/"remotion-composer")
                dependencies(HOME/"montage-env",["-r",work/"requirements.txt"])
        if os.path.lexists(path):
            raise FileExistsError(path)
        work.rename(path)

def verify(tool):
    if tool in WEB:
        run(["node","check.mjs"],HOME/"web")
    elif tool=="beats":
        run([python(HOME/"audio"),"-c","import librosa; print(librosa.__version__,librosa.onset.onset_strength)"],HOME)
    elif tool=="montage":
        run([python(HOME/"montage-env"),"-c","import yaml,pydantic,jsonschema;print('pipeline imports OK')"],HOME)
    elif tool=="ae":
        run(["node","--check","build/index.js"],HOME/REPOS[tool][0])
    elif tool=="paint":
        run(["node","--check","render.mjs"],HOME/REPOS[tool][0])
    elif tool=="opus":
        assert len(json.loads((HOME/"awesome-opus5-5-videos/data/videos.json").read_bytes()))>0
    elif tool=="lemo":
        assert sum(1 for f in (HOME/"lemo-opuscar/styles").glob("*/style.json") if f.parent.name!="_template" and json.loads(f.read_bytes())["slug"])>=99
    else:
        name,pattern=REPOS[tool]
        assert next((HOME/name).glob(pattern)).stat().st_size>0

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("tools",nargs="+",choices=ALL+["all"])
    ap.add_argument("--install",action="store_true")
    ap.add_argument("--verify",action="store_true")
    args=ap.parse_args()
    bad=False
    checked=set()
    for tool in (ALL if "all" in args.tools else dict.fromkeys(args.tools)):
        try:
            if not present(tool) and args.install:
                install(tool)
            if not present(tool):
                raise RuntimeError("missing or incomplete")
            key="web" if tool in WEB else tool
            if args.verify and key not in checked:
                verify(tool)
                checked.add(key)
            folder = "web" if tool in WEB else ("audio" if tool=="beats" else REPOS[tool][0])
            print(tool, "CHECKED" if args.verify else "PRESENT", HOME/folder,flush=True)
        except (OSError,ValueError,RuntimeError,subprocess.SubprocessError,KeyError,AssertionError,StopIteration) as exc:
            print(tool,"UNAVAILABLE",str(exc),file=sys.stderr)
            bad=True
    return int(bad)

if __name__=="__main__":
    raise SystemExit(main())
