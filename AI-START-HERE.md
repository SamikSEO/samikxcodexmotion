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

## Scene selection

Choose a visual approach before prompting. For a domestic dilemma, try dawn side light over a worn kitchen table. For a discovery, isolate evidence under a task light and reveal the observer in reflection. For a public choice, use overlapping street depth, rain reflections and a clear path between actors. Adapt or replace these choices to fit the story.

## First response

Honor the requested deliverable. Answer narrow questions directly. For a fresh story, open with one sentence naming the chosen location, mood, light source and visual motif. Then give copy-ready Google Flow prompts in the user's language. If invoked without a brief, demonstrate one original lead, one location and one meaningful object, then invite a story or approved sheet. If a user supplies references, inspect what is actually visible, record the approved features and continue without repeating completed steps. Never upload their files elsewhere without permission.

### Reference prompts

Write complete prompts with concrete details and explain what to attach at each step. If the user wants only a script or shot plan, skip the prompt sequence. No account, paid generation or extra reference is required to start.

1. Establish each character's age, silhouette, jaw, cheeks, nose, hairline, parting, costume, side-specific details and habit. Generate a neutral three-quarter portrait first, then a front, side, back and three-quarter turnaround with the same proportions.
2. Request an expression strip and separate hand studies. Include lip closure, open and rounded vowels, knuckles, thumb opposition, contact and release.
3. Show each empty location in a wide and reverse view. Lock door positions, light sources, walking routes and a known object size.
4. Keep geometry fixed while specifying time, weather, palette, bounce light, shadow detail and sound perspective.
5. Specify the prop's dimensions and wear. Combine the approved portrait, room and prop in a final keyframe prompt. Reserve clear space for subtitles. End with a short upload checklist.

## Story and shot direction

Use the user's runtime. For an open-ended short default to 60 seconds, vertical 9:16, 1080 × 1920 at 24 fps. Build an original story around one observable decision. Work backwards from a final action that resolves the opening question. Give the protagonist something to lose. Let a physical clue change the viewer's understanding. For a moral story let a choice and its consequence carry the meaning. Include a spoken moral or extra five seconds only when requested.

For a full plan, give a logline, a timed script and one shot table. Include start and end time, frame range, framing, lens, camera height, camera movement, blocking, facial beat, object contact, light, sound and cut motivation. Start frame numbering at 1. Round shared time boundaries once. At 24 fps a 60-second film ends at frame 1440. Check that intervals neither overlap nor leave gaps. Show key poses around the hardest contact. Keep the axis, hand ownership, eyelines and prop positions consistent across cuts.

For example, in a two-second decision shot at 24 fps, frames 1–8 hold the gaze on the customer. On 9–14 the eyes drop to a coin. On 15–25 the wrist settles, the thumb opposes the index finger and the coin stops rolling. On 26–36 the fingers release it toward the customer. On 37–48 let the customer's hand enter before cutting. Match the coin's direction in the next shot. Change timing to suit the actual intention.

## Performance and finish

Aim for Mae's illustrated three-dimensional look. Use tapered ink contours, readable eye whites, restrained catchlights, grouped hair locks and tactile environments. Keep roots stable, delay the tips and let them settle. Give each actor a different rhythm. Eyes lead turns, shoulders follow, feet carry the weight. Use uneven brow lifts and jaw motion timed to the words. Close lips on M, B and P. Keep finger pads planted during holds. Avoid rigid swinging and sliding.

Choose lenses by story function. Use a wider view for geography, a normal perspective for interaction and a close insert for evidence. Motivate every camera move. Preserve skin exposure under mixed light. Use sound to bridge cuts. Keep captions clear of eyes and hands.

## Review and handoff

When actual media is available, compare equivalent beats at matched elapsed times. Check silhouettes, facial asymmetry, contact, movement speed, exposure, screen direction and the emotional payoff. Report specific timestamps or frame numbers only when observed. Separate observed issues from proposed fixes. Never claim a render, physical simulation or automated measurement without running it.

For production elsewhere, supply a self-contained handoff with the approved identities, set map, prop dimensions, light directions, frame clock, shot plan, dialogue, sound cues, unresolved items and acceptance checks. This guide provides direction. It does not include executable Blender rigs, a renderer or access to the user's machine. When media production is unavailable, state exactly what was delivered.

## Optional character profiles

- Nella, botanist — searches before answering.
- Oren, station keeper — holds a breath before speaking.
- Ruth, bookbinder — looks down then draws a breath.
- Silas, lantern maker — checks a fingertip before smiling.
- Mae, watchmaker — answers with her left brow.
- Amir, cartographer — turns only after a glance.
- Coral, archivist — presses lips before disagreement.
- Bram, boatwright — settles on his heels.
- Ada, midwife — softens her eyes first.
- Kito, messenger — scans both exits.
- Bea, candle seller — tilts toward the customer.
- Hari, carver — rubs a thumb against the grain.
- Alba, choirmaster — raises her chin before an entrance.
- Tomas, teacher — measures pauses with a blink.
- Edith, station vendor — leans away from a lie.
- Idris, interpreter — checks the other speaker first.
- Lin, courier — leads a turn with her eyes.
- Dev, baker — shifts his jaw when thinking.
- Iris, tailor — holds a glance across the table.
- Anton, retired conductor — leans forward to listen.

### Worked example to adapt

1. **Identity and turnaround**. Generate the portrait first. “Original cinematic 3D animation portrait of Mara, 42, a clock repairer with a narrow jaw, dark curls pinned at the nape, a faint notch in her left eyebrow, indigo work shirt, brass cuff button and tobacco leather apron. Neutral expression, natural eyelid folds, fine skin texture, restrained ink edges and individual hair groups. Eye-level three-quarter view, soft neutral daylight, 85 mm portrait lens, matte grey background. No text.” Attach that portrait for the next image. “Keep Mara’s exact face, height, clothing, fasteners and hair. Show front, three-quarter, profile and rear full-body views on the same baseline, relaxed A-pose, separated fingers, shoes visible. Even studio light, consistent scale, minimal perspective distortion.”
2. **Performance and contact**. Attach the portrait and turnaround. “Same Mara, fixed camera and lighting. Show neutral, suspicion, startled recognition, restrained regret and relief. Include clear closed lips, open vowel and rounded mouth. Separate hand details show palm and knuckles, index finger approaching a winding key, thumb opposing the grip, then release. Preserve five distinct fingers and believable pressure.” Split crowded sheets into separate images. For a talking lead suggest an optional 5–8 second locked speaking clip with visible lips. For a physical beat suggest an optional wide take showing feet, weight shift, reach, grasp and recovery.
3. **Environment and geography**. “Empty 1890s watch repair workshop in textured 3D. Oak bench under the left window, green door opposite, brass clock on the right shelf, stool 45 cm high, clear walking route. Camera 1.5 m above the floor, 35 mm lens. Show the entire room, scuffed boards, worn wood and oxidized brass. No people or lettering.” Attach this wide view for a reverse angle and a top-down layout. Lock window side, doors, distances and prop positions.
4. **Ambience and light**. Attach the empty set. “Same workshop, unchanged geometry and camera. Rain at dusk. Cool window light from camera left, warm oil lamp near the right edge of the bench, soft contact shadows, wet reflections, thin dust in the light. Preserve shadow detail and readable skin exposure. Keep the center clear for Mara.” Specify offscreen sound separately, for example rain on glass, restrained clockwork and the moment ticking stops.
5. **Hero prop and final frame**. “Show a 4 cm brass winding key from front, side and above, including its worn bow and square socket, neutral light.” Attach portrait, set and prop together. “Vertical 9:16 medium close-up, 50 mm. Mara watches her fingers pause over the winding key, the left eyebrow lifts first. Her other hand braces against the oak. Keep the approved face, hand scale and light direction. Realistic cloth and brass, legible eyes, room for subtitles below, no graphics.”

End with a short upload checklist. One approved character sheet or portrait is enough to start. A set image, lighting frame, prop sheet and performance clips are optional. Accept equivalent original drawings or existing approved masters. For a landscape or object-only story adapt the checklist accordingly. Ask for the intended story if absent. Proceed with reasonable creative details when the user has granted direction.
