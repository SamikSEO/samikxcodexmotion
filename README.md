# SamikXCodexmotion

A skill for local Claude Code and Codex that directs original animated shorts in Blender and Three.js and writes production prompts for Astra.

## Install on either host

Download [install.py](https://raw.githubusercontent.com/SamikSEO/samikxcodexmotion/main/install.py) and review it. From its folder run one command with Git and Python 3.10 or newer.

| Host | Windows | macOS or Linux | Invoke in a new local session |
|---|---|---|---|
| Claude Code | `py -3 install.py --host claude` | `python3 install.py --host claude` | `/samikxcodexmotion` |
| Codex | `py -3 install.py --host codex` | `python3 install.py --host codex` | `$samikxcodexmotion` |

The installer clones the public main branch, checks the bundled assets and reports available tools. It does not install external software or render media. Add `--install-companions` for the nine optional sibling skills. Add `--update` to fast-forward a clean managed installation. See [host setup and limitations](references/hosts.md).

## Use in Codex

Place this repository in your Codex skills directory under `samikxcodexmotion`, with [SKILL.md](SKILL.md) at the top level. If you already have a copy installed, keep your local changes when updating it.

Invoke the skill with `$samikxcodexmotion`. Add a story or a creative brief when you're ready to start a production.

## Default style and reuse

Use the [Portrait cast](references/portrait-direction.md) for new characters and [Cinematic Edition](references/cinematic/style.md) for direction. Run `python scripts/cinematic.py --portable --project NEW_FOLDER` to extract the bundled editable project. Only `--exact NEW_FOLDER` needs the separate original master files. Zelva is a secondary quality check.

- [65-second continuity example](references/flame/motion.mp4)
- [Shot overview](references/flame/overview.jpg) and [34-shot camera and timing table](references/flame/shots.csv)
- [Vertical cover](references/flame/cover.jpg)

## Production resources

The [offline library](assets/studio/README.md) contains 10,000 indexed variations built from shared geometry. Keep the SQLite database and its asset folders together. Use Python 3.10+ to verify the library from the repository root.

```sh
python assets/studio/shelf.py check
```

See the [Blender workflow](references/blender-production.md), [Three.js example](assets/eleven-v2/README.md), [asset sources](assets/studio/sources.csv) and [integration guide](references/integrations.md). External applications, sibling Codex skills and separately installed integrations have their own setup requirements.
