---
name: motion-director
description: "Direct body acting, retarget a performance to Studio52 and correct contacts in Blender."
---
# motion-director

Run scripts/capture.py input.mp4 track.json with the MediaPipe capture environment Python on upright constant-rate single-performer footage. Inspect missing indices. Interpolate short gaps only, hand-key longer gaps or failed tracks. Sample frames by time at recorded fps.
Block intent, anticipation, weight shift, impact and recovery in frames. Without footage, key these poses directly. For Three.js import applyBody from scripts/retarget.mjs and call applyBody(THREE,actor,track.frames[i]) after resetting the base pose each frame. Check anatomical left against source. Hip-relative landmarks provide directions only. Animate root travel separately.
In Blender use calibrated FreeMoCap exports if supplied. Align rest axes and scale before retargeting. Set ankle IK targets in world space for each plant, knee poles forward, ease influence at lift and landing, then bake visual transforms on a duplicate. Scrub heels and grips in side view and log world contacts for inspection.


Resolve scripts relative to this skill. Use fresh project output paths and preserve source files.
