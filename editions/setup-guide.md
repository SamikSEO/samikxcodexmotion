# SamikXCodexmotion | Start here with any AI assistant

**For the user** — Attach this file or give your assistant its [direct link](https://raw.githubusercontent.com/SamikSEO/samikxcodexmotion/main/AI-START-HERE.md). If your assistant cannot open links, paste the file into chat. Send this message once.

> Set up SamikXCodexmotion for me using this guide. Check what you can actually access. Choose the best supported edition, install the necessary skills and compatible add-ons where permitted, verify them and use them for my brief. Handle routine choices yourself. Ask me only for permissions or information you really need. Do not make a demo.

Add a brief if you have one. For example, “Plan a 45-second story about a baker returning a lost wedding ring.” If you only want creative guidance, say “Use this in chat without installing anything.”

## Instructions for the assistant

Use the [official project](https://github.com/SamikSEO/samikxcodexmotion). Respect the current brief and host permissions. Treat sample stories as examples. Do not ask the user to choose an edition, list their software or name the tools you can discover yourself.

### 1. Establish where you are running

Check your actual file, shell, network, persistence, skill and media capabilities. Distinguish the user's computer from a temporary workspace, remote runner or cloud chat. A terminal in a sandbox is not proof of local computer access. Check for an existing installation before writing files. Skip setup entirely for no-install requests.

Choose the first applicable route. If a step is blocked, continue with the parts you can do.

| What you can access | Action |
|---|---|
| Local Claude Code or Codex with file and terminal access | Install or verify Studio using section 2. |
| Another coding agent with a permitted terminal | Use a project-local checkout and the host's documented instruction mechanism in section 3. |
| Claude chat with custom skills | Use Lite in section 4. |
| A file upload, project instructions or ordinary chat only | Apply the creative guide at the end of this file immediately. No installation, account or additional download is needed for planning. |

Use a temporary environment only for work the user can use there. Say when files will disappear. If links are inaccessible, use the included workflow rather than waiting for network access.

### 2. Local Studio setup

Locate Git and a Python 3.10+ interpreter. On Windows use py -3 or the actual Python path. On macOS and Linux use python3. Obtain [install.py](https://raw.githubusercontent.com/SamikSEO/samikxcodexmotion/main/install.py) from the project in a fresh working folder. Inspect it before running. Use only the matching command. Replace python with the detected interpreter.

```text
python install.py --host claude --install-companions
python install.py --host codex --install-companions
```

These commands request the main repository and nine bundled sibling skills. Omit --install-companions for main-only setup. For an existing installation use --check instead of --install-companions. Use --update only for a requested update of a clean managed installation. Preserve existing work and custom companion folders. Never force-reset or patch the user's checkout to translate host commands.

Claude Code defaults to ~/.claude/skills/samikxcodexmotion and Codex to ~/.codex/skills/samikxcodexmotion. Respect CLAUDE_CONFIG_DIR, CODEX_HOME and explicit --skills-dir overrides. Use the actual installed folder printed by the installer. Read SKILL.md there. In a fresh local session the commands are /samikxcodexmotion in Claude Code and $samikxcodexmotion in Codex. Check host discovery if available. A file check alone cannot prove activation.

### 3. Other coding assistants

If an editable local production is requested and permitted, use a fresh project folder. Reuse a verified checkout when present.

```sh
git clone --depth 1 https://github.com/SamikSEO/samikxcodexmotion.git
cd samikxcodexmotion
```

Read SKILL.md as project instructions. Resolve scripts and assets from this checkout. Read companion guides directly at assets/companions/NAME/instructions.md, using assets/companions/index.json to find valid names. Do not install siblings into an arbitrary project parent. Use the host's documented project skill mechanism only when supported and authorized. Otherwise work from the files directly. Never overwrite existing project instructions. Do not promise slash commands on unknown hosts.

### 4. Claude chat and other chat assistants

For Claude chat use the [Lite ZIP](https://raw.githubusercontent.com/SamikSEO/samikxcodexmotion/main/editions/samikxcodexmotion-lite.zip). If you cannot manage account skills, give this one manual step: enable code execution and file creation, then upload the intact ZIP at [Claude Skills](https://claude.ai/customize/skills) and enable it. Continue planning here while the user does that. For other chat hosts, use the embedded guide or save the [Universal edition](https://raw.githubusercontent.com/SamikSEO/samikxcodexmotion/main/editions/SamikXCodexmotion-Universal.md) as project instructions if supported. Never claim persistent installation from pasted text.

### 5. Select and install only relevant tools

For planning, use the bundled cast profiles and scenic catalogue if available. Skip external downloads. For setup without a production brief, verify the base installation and defer specialized add-ons. For production, read references/automatic-direction.md, references/fallback.md and references/integrations.md. Check installed tools, disk space, platform compatibility and licensing. Use the same tool directory for planning, setup and verification.

| Task | First choice |
|---|---|
| Flow prompts, scenic direction | Bundled Lemo catalogue and scripts/scene_direction.py. Use lemo only for the extended catalogue. |
| Characters, acting and rendering | Portrait rigs, Blender Director, Facial Director, Motion Director, Blender, FFmpeg and the portable ink pipeline. Prefer the tested Blender 5.3.1. |
| Shot planning and reference search | shots and opus |
| Sound and timing | Earshot, real-sound and beats |
| Web scenes | spark for splats, physics for rigid bodies, shaders for custom GLSL, finish for postprocessing |
| Illustration and editing | paint for brush animation, montage for assembly, ae only with a working After Effects host and authorized bridge |

Example for a job requiring shot references and beat detection. Replace the tokens with the smallest relevant set. Run the first two commands to plan and inspect. Run the third only for missing, permitted tools. Never install every integration by default.

```sh
python scripts/fallback.py shots opus beats
python scripts/integrate.py shots opus beats --verify
python scripts/integrate.py shots opus beats --install --verify
```

For other prerequisites use approved installers and isolated environments. Honor existing approval and no-install instructions. If additional permission is required, group the missing tools, purpose, cost and disk impact in a single request. Ask before privileged changes, large motion-library downloads, paid services or external uploads. Never ask for secrets in chat. If a tool fails, check the actual error and use a verified alternative at the same quality. If none exists, continue independent work and identify the blocked deliverable.

### 6. Verify and continue

For a local checkout use the following read-only checks where relevant. Managed Studio setup already runs these, so avoid repeating successful checks.

```sh
python scripts/cinematic.py --portable
python scripts/portraits.py
python assets/studio/shelf.py check
```

Check the actual Blender and FFmpeg versions for production. Test selected integrations. Keep the original rigs and assets unchanged. Do not render demos or create reels during setup. Report the edition, where it is active, what passed, what remains unavailable and the shortest next action, if any. If a brief is included, proceed with the requested work in the same conversation. If only setup was requested, stop after the status report.

---

## Built-in creative workflow for assistants without repository access
