# SamikXCodexmotion | Start here with any AI assistant

**For the user** — Attach this file or give your assistant its [direct link](https://raw.githubusercontent.com/SamikSEO/samikxcodexmotion/main/AI-START-HERE.md). If your assistant cannot open links, paste the file into chat. Send this message once.

> Install and configure https://github.com/SamikSEO/samikxcodexmotion following AI-START-HERE.md. Automatically handle everything within your capabilities. Use Studio by default on Codex and Claude Code. Verify before delivery. No demo or reel.

Add a brief if you have one. For example, “Plan a 45-second story about a baker returning a lost wedding ring.” If you only want creative guidance, say “Use this in chat without installing anything.”

## Instructions for the assistant

### Mandatory quality rule

Studio is the default for local Codex and Claude Code. Use it even if a chat edition is easier. If the host lacks required access, keep final production on HOLD, identify the missing capability and continue only with useful authorized preparation. Never label planning, a partial render, a lower-quality substitute or a copied reference as a finished production. Read [the Studio release contract](https://github.com/SamikSEO/samikxcodexmotion/blob/main/references/studio-gate.md). When the guide is offline and the gate is missing, stop at a clearly labelled handoff.

| Actual capability | Obtain or use | Do not obtain or assume |
|---|---|---|
| Codex or Claude Code on the target computer | Studio checkout and bundled companions. Check existing files and use the matching host installer only when needed. | No Lite or Universal substitute. No duplicate checkout, host plugin or access to another app assumed. |
| Another authorized local coding agent | Studio in a project folder if it can run the same checks. Read the bundled instructions directly. | No invented host configuration, global command or privileged installation. |
| Browser chat with custom skill support | Claude chat can import the Lite ZIP. Other hosts can use the Universal text. | No executable installer, Blender, model pack or motion archive in a chat-only workflow. |
| Temporary sandbox or remote runner | Use text first. Stage Studio there only for authorized work with enough space and a usable return path. | No claim of permanent installation on the user's PC. Never transfer private media to a remote service without permission. |
| No file, network or shell access | Read the built-in workflow below. Produce prompts, planning and a precise handoff. | No downloads, simulated checks or claims that files were installed. |

Identify capabilities through available tools, not model branding. If the user requests setup only, verify and stop. If all you receive is a link without a task, do not infer permission to install.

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

Confirm that scripts/studio_gate.py and references/studio-gate.md exist. Older installs may lack the gate. Use the current installer for an authorized update. Never treat a failed update as a successful setup.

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

**Studio requirements by stage**

- Base setup needs Git and Python 3.10+ for the installer. The repository already supplies 20 Portrait rigs, the portable production source, 12 locations (four bundled models and eight built locally on demand), Lemo metadata and the companion bundles. Do not fetch duplicate assets. The separate exact-copy master is only for unchanged reproduction.
- New film production requires Blender 5.3.1 or a newer compatible build passing the rig checks, FFmpeg, FFprobe, NumPy and OpenCV. Verify the renderer and grading environment, the portable ink build or an explicitly approved equivalent, and the actual shot reference. Install Pillow and other libraries only where a selected script requires them. Use local authorized media. Do not download an unrelated film as a reference.
- Body capture can use existing approved takes or hand animation. Only obtain the separate CMU library for capture-dependent work with permission and sufficient disk. Do not download LAFAN1 for production. Only use speech or tracking tools when the brief requires them. Never assume paid services, automatic Google Flow access, After Effects or an API key.
- If RAM, disk or a tool fails, preserve target quality. Change scheduling, repair setup or move to an authorized compatible host. Do not cut frame rate, resolution, animation detail or review coverage to pass.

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
python scripts/studio_gate.py assets
python assets/studio/shelf.py check
```

Check the actual Blender and FFmpeg versions for production. Test selected integrations. Keep the original rigs and assets unchanged. Do not render demos or create reels during setup. Report the edition, where it is active, what passed, what remains unavailable and the shortest next action, if any. If a brief is included, proceed with the requested work in the same conversation. If only setup was requested, stop after the status report.

### 7. New film delivery only

Prepare the shot manifest from the brief and evaluated scene following references/studio-gate.md. Run scripts/studio_gate.py preflight before the full render. Render only to a fresh internal candidate. Run inspect with its receipt, review every shot and every flagged frame against the reference and Mae standard, and repair failures. Inspect deliberately returns HOLD until review. Run release with the same receipt and separately recorded review. Only the verified output of a successful release is final. No AI may fill in approval by assumption. If a reviewer cannot see or hear the required evidence, keep HOLD and say what review is missing.

---

## Built-in creative workflow for assistants without repository access
