---
name: samikxcodexmotion
description: "Select Lemo scenic references and ambience before writing tailored Google Flow prompts for Samikcodex, then set up companion skills after upload. Use the SamikXCodexmotion Studio library to find, build and reuse 3D characters, props and environments. Direct original vertical narrative shorts for Blender, Astra or Three.js with expressive inked characters, anatomically grounded gestures, realistic environments, precise camera blocking, tactile action, narration, and sound. Use for Samikcodex, Samikcode animation requests, the Cinematic Edition house style, reference-first storytelling, reference breakdowns, shot plans, reusable production prompts, film thumbnails and Three.js films."
---

# SamikXCodexmotion

## Mandatory Studio release policy

Local Codex and Claude Code default to Studio. Read [the Studio gate](references/studio-gate.md) before any new film work. Never fall back to Lite, Universal, a lower resolution, a still or an animatic for a requested final production. Planning and setup do not require rendering. For a new film use the required preflight, inspect and release commands. A candidate is internal only. Deliver only the verified output of release. Missing inputs, unavailable checks, unreviewed flags or failed gates mean HOLD. Fix, retest and report any remaining blocker. This takes priority over earlier examples or suggested alternatives. Never claim visual parity on the strength of automated checks alone.

## Host compatibility

Use the folder containing this SKILL.md as the skill root. For local Claude Code invoke /samikxcodexmotion and resolve sibling commands with a slash. For Codex invoke $samikxcodexmotion. Throughout the guides, dollar-prefixed skill names denote siblings, not shell commands. Resolve .codex/skills examples against the actual parent skills directory, including .claude/skills on Claude Code. Keep shell variables unchanged. Use absolute script and output paths. If a companion is missing, read assets/companions/NAME/instructions.md and resolve its resources there. Do not assume access to another host's plugins. Follow [host setup](references/hosts.md) for checks, permissions and updates.

Build an original short in which a tiny physical detail changes what the audience believes. Design the characters to read like moving ink drawings in a convincing three-dimensional world. Preserve the user's subject, runtime, audience, language and requested deliverable. Write a self-contained production prompt when asked for a prompt. When asked for code, implement the shots and test the result. When asked for a finished film, distinguish tested renders from plans.

## Performance and visual review

For location work read [the set library](references/story-sets.md). Use scene_direction.py to select physical geography alongside Lemo ambience before Flow prompts. Confirm the match against supplied art, carry it into staging and load only the required set. Build a custom location for unmatched briefs.

For new character performances use [acting direction](references/acting-direction.md) automatically. Block intention and body contacts first. Write a beat sheet per performer and shot, lead turns with gaze, stagger the listener's reaction, protect hand holds and let real speech cues own the mouth. Run scripts/direct_acting.py on compatible Portrait working copies before sculpt, grip, secondary motion and release checks. Preserve approved capture. For prompt-only work describe the beats without running Blender.

Use [natural facial acting](references/acting-direction.md#natural-facial-acting) by default for new Portrait takes. Choose glances from the scene and accents from the performance. Preserve approved takes and captured acting. Review eyes, brows and expression changes at speed and across cuts.

For visible dialogue follow [recorded dialogue validation](references/acting-direction.md#recorded-dialogue-validation). Mark each visible speaker, pin isolated WAVs, check the animated mouth against the recording before rendering and verify the voice in the final mix. Hold on missing evidence or failed checks. Never relabel a speaking actor to bypass a failure.

For new productions use [performance tools](references/performance-tools.md) automatically at the relevant stages. Select a matching set and lighting preset after intake. Apply the default [Portrait anatomy pass](references/performance-tools.md#portrait-anatomy) before grip solving and cloth baking. Inspect knuckles, limb volume and fitted seams in motion. Apply Portrait facial correctives, near-contact grip solving and secondary dynamics in working copies after blocking. Bake three-zone hair and collar follow-through after final acting. When the wardrobe calls for a cape, apron or front overskirt, generate and bake it with --garment and --fabric unless an approved garment exists. Fit custom pieces separately. Run the default individual filament contact pass after garment baking. Inspect fast crossings, pinned roots, hems and body clearance before rendering. Review roots, silhouette, intersections and settling at speed and frame by frame. Hold delivery on any unresolved defect. Compare actual motion and lighting against available reference beats before delivery. Preserve approved masters and skip unrelated steps.

## Default character standard

On every invocation apply [Portrait direction](references/portrait-direction.md) to character choices, Flow prompts, Blender work and handoffs. Use the bundled Portrait cast, Mae’s face and hair detailing, individualized acting, evaluated grips and the ink and grade passes for new character work. This supersedes the old v1 cast and the earlier film’s character defaults for new identities only. Preserve approved returning characters. Use the Cinematic Edition for scene direction and continuity. Keep the Flow-first order. No demo or reel unless requested.

## Automatic fallback and quality control

Follow [automatic fallback](references/fallback.md) before any production setup, any provider substitution and any retry. After upload run scripts/fallback.py for the actual job before invoking installers. A no-install instruction overrides every setup recipe. For unavailable, restricted, incompatible or failed tools select a permitted alternative automatically, provision only when authorized and validate the affected shots against the same approved standard. Never change a required native format or sign off a regression. Continue independent work while a critical stage is on hold.

## Flow handoff

Before writing any Flow prompt, silently follow [scene selection and automatic setup](references/automatic-direction.md). Use the bundled Lemo catalogue when permitted, otherwise original direction, to choose and inspect scene references, lock ambience, then start the [Flow guide and upload workflow](references/flow-first.md). Give the user tailored copy-ready prompts for the cast, set, ambience, contact props and a finished keyframe before asking for uploads. With sheets already present, acknowledge coverage and continue in the same turn. For production after upload, check bundled skills with scripts/production_setup.py. Apply the fallback decision before installing any missing skills or using scripts/integrate.py. Use the selected tools directly. The guide changes intake only. Preserve all quality tests below.

## Portable production

After the guide and before new production, follow [portable production](references/portable-production.md) automatically. Verify the packaged Blender project and cast, use motion_setup.py for motion-dependent work, and plan full-quality batches with render_schedule.py. For compatible new ink productions set ink_queue to true before preflight and follow the [recovery instructions](references/render-recovery.md). Run render_queue.py after clearance. Reuse only verified checkpoints, hold on resource limits and never lower settings or replace the chosen renderer to resume. Apply fallback and permissions before any download. Keep Flow authentication local to each account. Never substitute a lower-quality render for insufficient hardware.

## Default style and reuse

Read [Cinematic Edition](references/cinematic/style.md) before production. Invoking $samikxcodexmotion alone or requesting “my preferred style” selects the final *The Price of a Flame – Cinematic Edition* master. Use its verified Blender project, camera tracks, character performance, lighting, sound and finishing pipeline as the default. For the identical film use the exact-copy command. For new stories work from a fresh project copy. Preserve approved identities and respect the current brief. Use Zelva as a secondary diagnostic only.

Coordinate Rea Video for reference analysis, the built-in Lemo catalogue for scenic direction before Flow, Blender for performance, Earshot for sound and the inspection skills for acceptance. Keep moving inked characters, believable environments, tactile contact and a visible payoff. Compare each critical action against the reference and the previous take. Fix regressions and retest before approval. For covers check silhouette, expression and focal hierarchy at thumbnail size.

## Default direction for narrative animation

Read [Ink performance and story direction](references/ink-performance.md) before planning character animation, revising a slow cut or preparing a production prompt. Use the four studies to refine individual gestures and transitions. Use the user’s current brief to override defaults.

- Aim for expressive inked acting with convincing physical depth. Favor three-quarter turns, asymmetrical expressions and foreshortened hands. Start in motion. Lead the viewer from an action to a physical clue and then to the person affected.
- For new premium character films, default to Blender with skinned actors, an animated acting test and evaluated contact checks. Use an illustrated or hybrid workflow when the brief calls for it or an existing film requires matching continuity. Name the actual medium. Keep anatomy and performance when blending styles. Avoid defaulting to hinged figures, rigid profiles, mitten grips or whole-body sliding.
- For a moral story, let a final visible choice resolve the opening conflict. Show who benefits and allow a reaction before fading out. Check that a silent viewer can explain the change.
- For renders, test an animated reach, a weight transfer and a reaction before the full encode. Inspect the moving sequence as well as individual poses. Use [gesture_strip.py](scripts/gesture_strip.py) for adjacent frames when useful. For prompt-only work, specify the same checks in the handoff.

## Local character and motion library

For new cast, acting and comparison work, follow the [performance library](references/acting-library.md). Search the 20 cast variants and 200 prepared motion recipes. Use the expression controls and matched-frame comparison alongside the existing tests. Keep all approvals pending until shot-specific review passes.

For each new character or animation production, follow [Samik Creator](references/samik-creator.md) before building or animating. Check the reusable cast and motion catalogue automatically. Reuse approved Blender masters, use supplied Flow sheets to lock new identities, and verify a short acting test. Keep LAFAN1 isolated for research. No extra skill invocation is needed.

## Automatic production skills

When SamikXCodexmotion is invoked, read the relevant sibling SKILL.md files directly without requiring additional user invocations. For production, use $asset-forge for cast, props and sets, then $continuity-director to lock shot states. Use $motion-director for physical acting and $facial-director for expression and dialogue. Run $animation-inspector on evaluated frame samples and the final encode. Repair and retest flagged issues. Skip unrelated stages for narrow requests. Never claim tracking or inspection without results.

For video sound design, read sibling $earshot for local effects and ambience and $real-sound for cue planning, licensed recordings, mixing and delivery. Align effect transients to contact frames, preserve dialogue clarity and verify the final mix. Respect silent and setup-only requests.

## Studio integrations

Read [the local integrations guide](references/integrations.md) when choosing cinematic references, a shot recipe, physics, scans, shader effects, music cues or editing tools. Use scripts/studio_tools.py to search the local indexes. For Astra style inspiration use the installed $gpt-6-3-astra-cases and its matching recipes. Select relevant examples from the requested medium and turn their techniques into an original plan. Preserve the user's art direction and existing cast. The user can invoke $samikxcodexmotion alone.

Use the separate web runtime for new React Three Fiber, Spark, Rapier and postprocessing projects. Use scripts/beat_grid.py with the dedicated librosa environment for audio timing. Respect the commercial limits in the guide. Do not run demo renders for setup requests.

## Reusable 3D library and automatic creation

Treat “SamikXCodexmotion Studio” and “SamikXCodexmotion” as this same workflow. For a new production, first read [the local 3D library](assets/studio/README.md). Use the installed skill directory as the base for all paths. The library contains 10,000 indexed variants from shared meshes. Preserve existing cast identities across shots and sequels.

1. Extract the cast, wardrobe, interactions, hero objects, background objects, set, time and mood from the script. Search the local library using assets/studio/shelf.py find with short terms. Search the custom store too. A useful Python on the original Windows machine is %USERPROFILE%\.faceless-shorts\venv\Scripts\python.exe. Only Python 3.10+ standard libraries are needed to search or export.
2. Export chosen IDs to fresh project paths with shelf.py export ID FILE.glb. Save a project asset manifest with names, IDs, origins, scale, alterations, character continuity and licenses. Use the included zelva.mjs for deterministic Three.js clips and morphs. Lighting and material sources are in the lighting and surfaces folders.
3. When a design is missing, build it without requiring another skill invocation. Use $blender-director with a copy of the source builders, or write a custom bpy model. Vary silhouette, proportions, wardrobe construction, rig, hair and movement for a new lead. Design the actual architecture for a new location. Use discover.py to check Poly Haven and ambientCG for suitable surfaces, props and light probes when useful. Avoid simply recoloring a lead or location that calls for a new design.
4. For an original reusable addition, verify the self-contained GLB and save a new U- identifier using shelf.py keep, a meaningful label and --source. Preserve the editable .blend with the project. Do not overwrite the shared masters. Keep private user likenesses, private source documents and restricted assets project-local unless explicitly authorized for reuse. Test scale, skin weights, eye and mouth motion, intersections, contacts, and the actual deliverable. Respect requests for setup only or no demo.
5. When the user wants Nano Banana image references and the nanobanana MCP is configured, inspect list_models and use generate_image with model_tier set explicitly to nb3. The connector defaults to nb2. Ask for consistent front, side and back references, prop construction views, material studies or matching architectural elevations. Treat results as image references. Build real geometry, UVs, a rig and physically meaningful materials in Blender. Use only authorized inputs. Never upload private files, expose credentials or approve an unbudgeted charge. Follow the user's approved spending limit. Do not substitute a paid provider silently. If unavailable, continue the local 3D workflow, and identify any missing requested image work.


## Blender integration

For character films read [Blender production](references/blender-production.md). Use [blender_actor.py](scripts/blender_actor.py) for a fresh Studio52 actor or Rigify controls, and [blender_review.py](scripts/blender_review.py) for evaluated camera, grip and plant samples. Follow the guide for fitting, hand and foot IK, finger poses, facial correctives, capture retargeting when available, cloth, ink lines, lights and compositing. Test the most demanding five seconds internally before committing to a new full production. Preserve the user's requested medium. For a continuation, match the original style. Identify any pre-existing 2D shots separately from newly rendered 3D footage. Report what was actually built, tested and used.


For original 3D assets, rigging or native Blender deliverables use the installed $blender-director skill when available. Locate Blender on Windows at %LOCALAPPDATA%\CodexVideoTools\blender\blender.exe or via PATH. Use bpy in background mode for editable geometry, bone weights, shape keys and baked clips. Import GLB files into Three.js, check scale and animation timing, and retain the ink shader and camera direction in the web project. For setup checks, verify the API and exporter without creating a demo.

## Use the V2 production tools

For a finished film, code, upgrades or a demonstration, read [the production guide](references/production-v2.md). A working local [Three.js example](assets/eleven-v2/README.md) includes the cast, sets, GLB walking costume, sound, depth pass, edit and a complete camera track. When using that example, copy it to the project before editing. Replace story-specific elements for a new premise. Do not modify the installed example during a production.

For an Astra handoff, translate the preferred direction into self-contained shot and acting instructions. Use [the 62-second production prompt](references/astra-v2.md) as a structural example for the rendered V2 project. The separate 96-second proposal below is a longer alternative with different timing. Keep the correct clock and assets together.

Run `node scripts/check-takes.mjs` from the skill directory to validate the V2 cut list and camera samples. Pass a new project folder to validate a replacement export in the same format. Use [the replay helper](scripts/takes.mjs) to load poses. Distinguish the exported numerical choices from measurements of a reference video.

## Start with one decision

What will the audience misunderstand in frame one, and which visible act corrects it at the end? Use a concrete answer. A man leaves the cinema before every feature. A sound he recognizes finally keeps him in his seat. Invent a new cause, setting, cast, clue and resolution for each new story.

If only a topic is supplied, choose a plausible piece of original fiction, in the user's language, for a 9:16 frame at 24 fps. For an open-ended short in the preferred style, aim for about a minute of story with room for acting and sound. Fit any requested epilogue to the brief. If the user wants history, check the central event, identities, dates and causation against sources. Label fictional dialogue or reconstructions. Never pass invented people or incidents off as verified reporting.

## Learn the reference before prescribing the rig

When using the seven original examples, consult [the timestamped study](references/reference-study.md) if available. With new clips inspect a sparse overview, then adjacent frames around decisive gestures, reveals and changes in focus. Listen to the opening, one transition and the payoff when audio is available. Distinguish cuts, camera travel, optical enlargement, changes of focus and motion within a held view. Mark unverified settings as estimates. A flattened video cannot establish a unique lens, light rig or production technique. Match the visual logic through a new performance and original designs. Keep logos, source footage, recognizable cast designs, copied dialogue and source music out of the film.

**The recurring visual logic** is a readable first action, an unlikely reason, an object shown before its significance is known, a decisive shift of attention, a reaction allowed to finish and a final image that changes the opening. A large foreground shape can leave frame and hand the shot to a tiny witness deep in the same composition. A prop can come into focus halfway through a sentence, then cede focus to a face. A look or a light can reveal the cause before a cut.

## Write the sound and story together

1. Write the last visible act first. Give the protagonist a practical want, a physical habit and an emotional reason to hide it. Give a second character a mistaken assumption that the audience can share. Establish how that character could actually discover the truth.
2. Open mid-action with a moving silhouette or an object already under load. Within the first two clauses expose a contradiction. Establish geography by the time the first choice needs it. Replace explanations with evidence, e.g. three dates stamped in the same composition.
3. Make each scene cause the next. Introduce a sound or material detail quietly, repeat it in a different context, then pay it off through changed behavior. Plant the mechanism of the ending before the reversal. Avoid unrelated last-second rescues, moral summaries and engagement requests.
4. Write complete spoken sentences. Cut within them. Speak the crucial verb near the physical event and let a hand, object or eyeline occasionally lead the words by 2–5 frames. Save a brief stretch without narration for the decisive sound. Time the final voice track before locking cuts. Place captions by word timing. Leave real pauses uncaptioned.
5. Record continuity per scene. Include time, position, facing, which hand holds each object, damage, wardrobe, eye targets, light direction and sound carried across the cut. No object resets between angles. If time jumps, mark the cue that makes the jump readable.

## Draw the cast in volume

- For 3D characters, use a real skinned body with connected shoulders, elbows, wrists, articulated hands, feet and separate eye, lid, brow and jaw controls. Build distinctive silhouettes from the rib cage, chin, nose, hairline and posture. Adult starting proportions are 6.5–7.5 heads tall. Give close-up hands enough joints to form the actual grip. Test front, three-quarter and profile at the hero lens.
- Make a model sheet per actor. Specify one big silhouette, two asymmetries, one identifying color, habitual hand, resting expression, gait and six face poses. Keep these invariant through lighting changes. Model hair in grouped tapered locks. Place a few ink strokes along the flow of hair, stubble, eyelids and seams. Keep strokes attached to UVs or skinned geometry.
- Use two broad diffuse value regions plus a narrow edge accent. Tint shadows with the set's cool or warm bounce. Preserve a clear iris, upper lid and mouth corner in the dark. Use a depth-tested outline pass or an expanded backface shell with skinning and morph normals applied. At 1080 pixels wide start with 2–3 px outer lines and 0.8–1.5 px interior marks, tapering with distance. Skip invisible edges, doubled seams and noise in the eyes. Use dark plum, navy or brown ink sampled from local color.
- Keep drawings legible during acceleration. Change major body shapes decisively. Let a graphic expression hold for 2–4 frames while the camera, contacts and rigid props update every frame. Avoid mannequin poses, rubber hands, uniform toy gloss, identical faces, flapping mouths and synchronized crowd cycles.

## Make the set earn its realism

Work in metres. Draw a plan with door widths, floor heights, practical lights, camera clearances and the action axis. Build foreground occluders, a physical playing space and a receding layer. Repeat one architectural landmark to orient the audience. Use real geometry at silhouettes, bevels where light should catch, seams at construction joints, normal maps for fine relief and wear where hands or weather reach. Give every hero prop a thickness, mass, pivot, rest surface, grip and sound. Reserve the strongest small-scale contrast for evidence.

Use plausible PBR materials for scenery. In Three.js, base color and emissive color maps use sRGB. Roughness, metalness, normal and occlusion data stay linear. Use filtered environment reflections plus local sources. Metal belongs on exposed metal, painted surfaces behave as coatings. Use the same incident light direction, cast shadows, contact darkening and reflected color for inked actors and realistic scenery. Keep the actor's diffuse response graphic. Test highlights on eyes, knuckles, jewelry, wet floors and glass independently. Protect face readability against high-frequency backgrounds through focus and value grouping.

Specify source position, motive, color temperature, relative strength, shadow edge, practical falloff and transition frames. As a starting point use one dominant side or rear key, a fill 1.5–2.5 stops lower, and a narrow motivated edge. Use a calibrated neutral reference in a test frame. Lock exposure during reveals. Keep a dark object textured and a bright window below clipping. Animate the pool of light before cutting to its source. Localize bloom to hot practicals. Avoid global glow, uniform fog and noise swimming over the ink.

## Direct each movement

Assign one primary motion per beat. Give the first frame, last frame, move window, speed curve, subject distance, camera height, side of axis, vertical field of view, focus target, stable landmark and stop reason. Use a physical translation for parallax. Hold the lens during a dolly. Pan from a fixed point for an eyeline. Move through a foreground wipe only when an object actually crosses the lens. Hold the camera for a hard physical contact or an expression whose meaning is changing.

At 24 fps, begin with a 3–6 frame glance, a 2–4 frame head delay, torso turn and weight transfer, a 6–12 frame reach, staggered grip, then the load moving. For a heavy object, let muscles load against resistance first. Plant feet in world space. On grasp, solve palm and fingertips to named sockets, preserve the world transform at attachment, and transfer ownership on release. Track center of mass over support. Show a reaction before cutting away. A hit deserves a contact frame, recoil, overshoot and recovery. Vary timing by mass and intent.

Use the frame clock as the source of truth. At frame f sample story state at f/fps, pose the actors, solve contacts, evaluate world targets, set the camera, then render. Evaluate from absolute time or deterministic cached states so scrubbing backwards reproduces the pose. Never interpolate across a cut. For vertical FOV v and desired height H in metres at the target, distance = H / (2 tan(v/2)) with v expressed in radians. Use real depth for defocus and reset temporal history at cuts. A useful starting shutter is 144° for moves, tighter for quick hand evidence. Keep captions out of temporal passes.

## What to hand Astra

Supply a single paste-ready prompt including the following, with all choices filled for the new story.

- Title, fictional or factual status, premise, reversal, aspect, frame rate, exact frame count, and deliverables.
- Cast and prop specifications, a navigable set map, lighting states, a timed voice script and a short sound plan. Distinguish what the audience hears from production notes.
- A continuous shot list with start inclusive and end exclusive. Each row specifies the purpose, camera start and finish, height or target, vertical FOV, move curve and hold frames, action and contacts, visible background, focus, light change, sound, caption cue and motivation for the cut. Include critical local frame numbers. Preserve eyelines.
- Actual project architecture, licensed or original assets, deterministic scene evaluation and output instructions. If Astra cannot render directly, request runnable source, a local preview, a frame export path and an honest list of missing assets. No silent substitution of stills or primitive figures for final animation.
- Specify three motion proofs before expensive final frames. When producing the film locally, generate and review them yourself. Inspect a close reaction, a two-hand contact and a wide in which characters meet their environment. Then review the silent animatic, audio-only story and combined phone-size cut. Fix defects before final render.

For the longer 96-second planning example, read [Eleven Seconds](references/astra-prompt.md). For code use its [timed score](references/eleven-seconds.json) and [camera helper](scripts/camera.mjs) as a template. Replace its story-specific data for new episodes. The helper only controls the camera. It needs a scene, actors and target locators.

## Reject a weak cut

Check every cut at −2, −1, 0, +1 and +2 frames, every grip on contact and release, and each fast movement at quarter speed. At 360×640 the viewer should identify the lead, current task, important prop and direction within a second. Keep bright yellow or gold sentence-case captions around 77–81% of frame height, with a dark outline, usually 1–4 spoken words, clear of hands, faces and player controls. Test with captions hidden. Remove camera motion that competes with the clue. Check the reveal remains intelligible with no voiceover. Finish with the changed behavior. If a moral epilogue is requested, append it after the character resolution and verify the combined duration.
