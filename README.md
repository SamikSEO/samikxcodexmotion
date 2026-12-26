# SamikXCodexmotion

**[Portrait anatomy](references/performance-tools.md#portrait-anatomy)** adds 32 pose-driven corrective shapes to new working copies. The hands and fitted clothing respond to joint bends while the original rig and identity remain intact.

**[Natural facial acting](references/acting-direction.md#natural-facial-acting)** lets new Portrait reactions settle, times blinks to changes of attention and supports eye-only glances and word emphasis.

**[Recorded dialogue validation](references/acting-direction.md#recorded-dialogue-validation)** checks seven mouth controls against isolated speech, then checks voice timing in the candidate mix. Required for declared Studio speakers.

**[Memory-aware rendering and recovery](references/render-recovery.md)** schedules serial Studio ink batches, retries failed batches and resumes verified frames from disk. Production settings and final review stay in place.

**[Studio hair and fabric](references/performance-tools.md)** checks individual Portrait filaments against each other and animated body surfaces. Studio can generate a cape, apron or front overskirt panel and bake it with silk, linen, wool or leather settings.

**[Cinematic environments](references/story-sets.md)** — 12 editable locations with 4 lighting presets each. Studio builds the eight new sets locally on demand. Lite and Universal include all 12 location cards for planning.

**Studio character acting:** [Direct individual performances](references/acting-direction.md) with timed expressions, gaze, breath, head and shoulder response, speech cues and protected hand holds on the 20 Portrait rigs.

**Studio is the default for local Codex and Claude Code.** Start with [AI-START-HERE.md](AI-START-HERE.md). For new films follow the [mandatory Studio quality gate](references/studio-gate.md). A successful installation is not permission to deliver a film. Lite and Universal are for planning only.

## Start here with any AI assistant

Give your assistant [this single instruction guide](https://raw.githubusercontent.com/SamikSEO/samikxcodexmotion/main/AI-START-HERE.md) and send the message below. If the assistant cannot follow links, attach the file or paste its contents. You can also [read the guide on GitHub](AI-START-HERE.md).

> Set up SamikXCodexmotion using https://raw.githubusercontent.com/SamikSEO/samikxcodexmotion/main/AI-START-HERE.md or the attached guide. Choose the edition that works here, install and verify only the tools you can use with my permission, and continue with my brief. If you cannot install software, use the built-in creative workflow in this chat. No demo.

Add your story or task after the message. The guide includes an offline planning workflow for chat assistants. Local installation requires access to your computer.

A skill for local Claude Code and Codex that directs original animated shorts in Blender and Three.js and writes production prompts for Astra.

## Choose an edition

| Edition | For | Get started |
|---|---|---|
| **Lite** | Claude chat users who want story, Flow and shot direction | [Download the skill ZIP](https://raw.githubusercontent.com/SamikSEO/samikxcodexmotion/main/editions/samikxcodexmotion-lite.zip) |
| **Studio** | Local Claude Code and Codex users who want editable rigs, scripts and production tools | [Download the installer](https://raw.githubusercontent.com/SamikSEO/samikxcodexmotion/main/install.py) and follow the commands below |
| **Universal** | Other assistants that accept text or Markdown | [Open the standalone guide](https://raw.githubusercontent.com/SamikSEO/samikxcodexmotion/main/editions/SamikXCodexmotion-Universal.md) and paste it into a chat or attach it with your brief |

**Lite:** Keep the downloaded ZIP intact. Enable code execution and file creation in Claude, open [Skills](https://claude.ai/customize/skills), upload the ZIP and enable it. Your workspace must allow custom skills. See [Anthropic's instructions](https://support.claude.com/en/articles/12512180-use-skills-in-claude). Lite includes the cast sheet, 20 character profiles, 99 Lemo scenic entries and a worked Flow example. Use the linked Lite ZIP instead of GitHub's whole-repository archive.

**Universal:** This single text file includes the directing workflow, 20 written profiles and a worked example. It requires no installer. Lite and Universal prepare creative materials and production handoffs. Use Studio for local Blender work.

**Try this brief** in any edition. “Use SamikXCodexmotion to plan a 60-second story about a watchmaker who returns a customer's lost coin. Start with the character and room prompts, then give me a timed shot list.”

Maintainers can rebuild Lite and Universal with `python scripts/build_editions.py` and verify packaged content with `python scripts/build_editions.py --check`. Studio is the full repository and keeps the existing skill name.

## Install Studio on either host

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
