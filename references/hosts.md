# Host setup and updates

Use local Claude Code or Codex with access to the target computer. A web chat with an isolated filesystem cannot install on another machine. Install from the public repository using install.py as described in the README. Keep assets, scripts and references together.

- Claude Code uses ~/.claude/skills/samikxcodexmotion or CLAUDE_CONFIG_DIR/skills/samikxcodexmotion. Check /skills and invoke /samikxcodexmotion.
- Codex uses ~/.codex/skills/samikxcodexmotion or CODEX_HOME/skills/samikxcodexmotion. Invoke $samikxcodexmotion.
- Specify --host claude or --host codex explicitly unless exactly one host hint (CLAUDECODE or CODEX_THREAD_ID) is present. For project scope pass --skills-dir with the parent skills directory. Restart the local session after setup.
- Run install.py with the same host and --check for a file and dependency audit. This does not test command discovery, licenses, authentication or rendering. An existing manually installed folder is preserved. For a separately patched copy, back it up and reconcile intentional changes before replacing it. Never reset a dirty checkout.
- The main checkout receives updates with --update. Optional companion folders are separate copies. Existing siblings are preserved, including older versions. Prefer current bundled companion instructions if versions differ. Do not auto-publish local changes.

## Runtime

Use the actual skill root for scripts and a separate writable project folder for outputs. Use a local Python 3.10+ interpreter. Resolve venv executables under Scripts on Windows or bin on macOS and Linux. Prefer the tested Blender 5.3.1 for the Portrait scenes. Check BLENDER_EXE, PATH, Windows Blender Foundation installations or /Applications/Blender.app/Contents/MacOS/Blender. Verify actual executables and compatibility before production. Follow portable-production.md for FFmpeg, the ink compiler, fonts, capture data and grading tools. The public package includes editable production assets. Keep third-party terms and do not upload private project inputs.

For a missing dependency, use fallback.md, ask before installing external software and use an isolated environment. Never assume an authenticated service, a working MCP bridge, a particular graphics device or a Codex-only plugin in Claude Code. Use scene_direction.py with the bundled Lemo catalogue before Flow. The full Lemo checkout and Astra case collection are optional. Preserve all identity, contact and production checks. Report unresolved tools and stop dependent work if no equivalent is verified. No demos for setup.
