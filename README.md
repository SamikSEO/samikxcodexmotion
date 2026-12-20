# SamikXCodexmotion

A Codex skill for directing original animated shorts in Blender and Three.js. It also writes production prompts for Astra.

## Use in Codex

Place this repository in your Codex skills directory under `samikxcodexmotion`, with [SKILL.md](SKILL.md) at the top level. If you already have a copy installed, keep your local changes when updating it.

Invoke the skill with `$samikxcodexmotion`. Add a story or a creative brief when you're ready to start a production.

## Default style and reuse

The [Cinematic Edition](references/cinematic/style.md) is the default. Use `python scripts/cinematic.py --exact NEW_FOLDER` to copy the verified master or `python scripts/cinematic.py --project NEW_FOLDER` to extract an editable Blender project. The three source files are local to the production PC. See the guide for setup on another machine. Zelva is a secondary quality check.

- [65-second continuity example](references/flame/motion.mp4)
- [Shot overview](references/flame/overview.jpg) and [34-shot camera and timing table](references/flame/shots.csv)
- [Vertical cover](references/flame/cover.jpg)

## Production resources

The [offline library](assets/studio/README.md) contains 10,000 indexed variations built from shared geometry. Keep the SQLite database and its asset folders together. Use Python 3.10+ to verify the library from the repository root.

```sh
python assets/studio/shelf.py check
```

See the [Blender workflow](references/blender-production.md), [Three.js example](assets/eleven-v2/README.md), [asset sources](assets/studio/sources.csv) and [integration guide](references/integrations.md). External applications, sibling Codex skills and separately installed integrations have their own setup requirements.
