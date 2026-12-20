# Zelva | Secondary diagnostic

Use the user-supplied short *How A Whole Town Got Away With Murder* as a secondary check alongside the [Cinematic Edition](cinematic/style.md) for character acting, camera, rhythm, lighting, depth and finish. Learn from the performance. Create original characters and staging, preserving any approved identities. Never insert reference footage, dialogue, music or branding into a film. An explicit new brief takes precedence.

## Locate the source

The local review copy is 720 × 1280 at 24 fps, 2,445 frames. Keep the video and extracted frames outside the distributed skill. On another machine, set SAMIK_ZELVA_REFERENCE to the original file or put it under ~/Documents/Codex/SamikXCodexmotion-References/Zelva-reference.mp4. Run the following from the skill folder with Python, OpenCV and NumPy.

    python scripts/reference_review.py --zelva

If unavailable, consult [the reference study](reference-study.md), identify the missing evidence and label the result provisional. Never silently substitute a prior production or declare a match. For a different user-selected reference use its own timing and record its identity separately.

## Assign the work

1. SamikXCodexmotion owns the brief, continuity, shot list, review decisions and handoff. Start with the story beat and reference motion. Test library assets against the required acting range. Rebuild or replace weak geometry before committing to a long render.
2. Use local Rea Video for reference timing, camera and sound breakdown. Inspect actual frame sequences with the original audio. If unavailable use FFmpeg and the review helper. Record source ranges, actions, cuts, holds and what changes first. Separate observations from guesses about production methods.
3. When enabled, use Lemo-Opuscar for direction. Read DIRECTOR.md and applicable style and license files. Borrow relevant techniques such as edge light and background separation. Avoid imposing preset timing, CRT effects or a different character design. Respect explicit invocation requirements. When unavailable apply these principles directly.
4. Use Blender for 3D performance with skinned bodies, articulated hands, corrective shapes and independently controlled eyes, lips and cheeks. Use shot, motion, facial and continuity directors as appropriate. For a requested Three.js deliverable, check the exported deformation, materials and camera in the target renderer.
5. Use Earshot locally for measurement, ambience and foley with real-sound where available. Lock dialogue first. Preserve approved audio unless asked to remix. Judge consonant closure by listening and inspecting frames together. Loudness alone cannot locate a phoneme.

## Direct the shot

- Start with a character and expression sheet, then an environment and lighting sheet for a new film. Confirm visual continuity and prove the hardest interaction in motion before scaling up.
- Study zero-based frames 1677–1732 for a planted hand, weight gathering before a lift, the changing silhouette and the torso following the hand. Study 2275–2354 for eye focus, reaction holds and changes of framing. Find closer analogues in the full clip for different actions. Match intent and relative timing. Never force unrelated gestures into the same number of frames.
- Block anticipation, contact, pressure, release and recovery. Track finger pads, nails, wrist and prop in camera and world space. Separate a moving hand from the practical light. Keep contact grounded through a camera move. Avoid synchronized joints and repetitive rocking.
- Use eyelids, asymmetric brow motion, lip seals and cheek tension to express the decision. Keep jaw, teeth and tongue aligned. Let a stern line read as stern. Test small expressions at phone size.
- Preserve legible silhouettes with directional light, depth, occlusion, material texture, shadows and selective detail. Choose the palette from the scene. Give each camera move a subject and a stopping point. Reserve clear space for captions as the subject moves.

## Review and reject regressions

For a 24 fps shot, supply equal-length trimmed baseline and candidate clips. The following example compares production frames 250–305 with a 56-frame reference passage. Select a fresh output folder. For other rates keep original timing and use timestamp-aligned review copies.

    python scripts/reference_review.py --zelva --baseline A.mp4 --candidate D.mp4 --start 1677 --first 250 --out review-D

Inspect every group for a hero shot, every changed passage and all critical contacts. Compare action phases separately when timing differs. Review full-size crops, normal speed with sound, quarter speed, phone scale and adjacent cuts. Check posture, hand silhouettes, facial intent, camera acceleration, temporal flicker, light, caption collisions, audio sync and endpoint poses. For a new production use the first animated blocking pass as baseline.

Record the actual frame coverage, observed gap, severity, correction, retest and remaining limits. Distinguish decoded frames from inspected frames and installed tools from executed tools. Never approve by motion magnitude, a still image or a model's self-rating alone. Reject clipped fingers, slipping props, unintended expressions, unreadable captions, broken lip closures, unmotivated jumps and continuity errors. Save variants separately. If a correction breaks another criterion, preserve the stronger acting and repair the failed component. Recheck the final encoded result before replacing an approved cut. If resources run out, deliver a labeled work in progress with a precise handoff. Do not lower the standard.
