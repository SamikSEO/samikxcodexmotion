# Blender production for character films

Use the sibling blender-director skill. Direct an original performance with the ink-performance reference. For new premium character footage, start in Blender. For a requested illustrated treatment or a continuation, preserve the established design and explain any hybrid approach. Respect an explicit request for another renderer. For prompt-only jobs, put the relevant production and review steps into the prompt.

## Begin with an acting test

Choose the hardest five seconds of the actual story. Block a look, a change in balance, a grasp, an action that moves an object and a visible reaction. Use the production lens, costume and lighting. Render a low-resolution sequence, watch at speed and inspect contact frames. Correct the rig before multiplying defects across shots. Keep these tests internal unless requested. Skip media generation during setup.

Check Blender and render devices at runtime. Time a representative frame. Estimate total time from measured frame cost and the required count. On CPU, reduce bounce count and preview resolution, use controlled shader ramps and cache static sets. Retain physical movement and camera depth. Test EEVEE on the actual host before relying on it. Report a genuine blocker and the component it affects. A CPU-only Cycles result says nothing about whether a rig can be built.

## Start a native project

The following PowerShell examples use a fresh working directory. Set the paths for the current installation. Pick one actor route.

~~~powershell
$skill = "$HOME/.codex/skills/samikxcodexmotion"
$bl = "$env:LOCALAPPDATA/CodexVideoTools/blender/blender.exe"
$py = "$HOME/.faceless-shorts/venv/Scripts/python.exe"
& $py "$skill/assets/studio/shelf.py" export C0085 actor.glb
& $bl -b --factory-startup --disable-autoexec --python-exit-code 1 --python "$skill/scripts/blender_actor.py" -- actor.blend --studio actor.glb --fps 24 --frames 120
~~~

This route imports a Studio52 GLB, keeps its original skeleton and face shapes, disables imported action playback, and adds four world-space goals. Start with the JSON inventory beside the blend. Check the source and usage terms of any chosen library base. The studio has MakeHuman-derived geometry. A separate MPFB add-on is optional.

For a custom character, generate a Rigify starting rig instead.

~~~powershell
& $bl -b --factory-startup --disable-autoexec --python-exit-code 1 --python "$skill/scripts/blender_actor.py" -- custom.blend --rigify --fps 24 --frames 120
~~~

This route supplies a metarig and generated controls without a body mesh. Sculpt or import an appropriate licensed body. Fit the metarig in edit mode, regenerate the rig, bind to deformation bones, paint weights and stress-test shoulders, wrists, elbows and hips. Correct volume loss using pose-dependent shape keys. Keep the two rig systems separate unless explicitly retargeting. Both scripts use fresh project paths and do not save application preferences.

## Performance pass

1. Set scene scale in metres. Block feet, pelvis, spine and center of gravity before the head and fingers. Use a local authorized performance or capture track if available. Retarget from the rest pose, check scale and handedness, then correct root travel, ground contacts and missing detections by hand. Without capture, author the key poses and breakdowns. Describe accurately which method was used.
2. Studio goals start with IK influence zero. Align Goal.LeftHand and the corresponding other goals to the current wrist or ankle before blending influence. Set elbow and knee poles for the intended bend plane. Pin the supporting foot through stance. Move the generated Contact markers from joint origins to the actual grip or sole points. Add fingertip and opposing thumb markers. Close fingers in sequence around a named socket. Key ownership with a preserved world transform. Check from the side for clipping and thumb pressure. Bake evaluated transforms for export.
3. Drive jaw, lips, lids, gaze and brows separately. Sync consonant closures to isolated speech. The eight Studio52 shapes provide a starting range. Add asymmetrical smiles, cheek compression, lip closure and other corrective shapes where the framing calls for them. Apply the sibling facial-director and motion-director guides. Avoid driving the same jaw channel twice.
4. Fit clothing to body motion. Use corrective poses at compressed joints. For free hems, scarves and hair, use a pinned cloth simulation with collisions or secondary bones. Bake from the same start frame, include preroll and check intersections during quick turns. Inspect hand silhouettes after every costume change.

## Image and sound

Use a perspective camera and a real foreground, action plane and background. Choose focal length to preserve facial proportions and hand foreshortening. Track the eyes or the point of contact. Motivate the next camera move with what the viewer needs to discover. Hold the lens during a dolly. Keep focus changes legible.

Use a motivated key, softer opposing fill, local practical light and contact shadows. Give scenery PBR materials, bevels and believable texture scale. Use cel ramps with normal-based accents for skin, and Grease Pencil Line Art or a deformation-aware outline pass for silhouette and selected creases. Check line stability on hands, eyes and hair across frames. Match practical brightness and color across cuts. Composite transparent passes over the set, localize glow to emitters, preserve blacks, then add typography outside depth effects.

Mix in a floating-point bus. Normalize integer sound files using their decoded dtype, including 24-bit PCM exposed as signed 32-bit. Check levels, listen through peaks and review the final encoded file at transitions. For an explicitly requested moral card, resolve the action first and use the same cast or motif, type, palette and voice. Add extra duration only when requested.

## Evaluate, then deliver

Use a project-local JSON map with actual object names. All frame offsets below are zero-based relative to the Blender start, with exclusive ends. Include only applicable checks.

~~~json
{"cuts":[60],"plants":[{"marker":"Contact.LeftFoot","first":3,"until":17}],"contacts":[{"name":"grip","a":"Contact.RightHand","b":"HandleSocket","first":20,"until":46}],"anchors":[{"marker":"EyeTarget","first":0,"until":60}],"sync":[{"name":"click","frame":24,"seconds":1.0}]}
~~~

~~~powershell
& $bl -b --disable-autoexec shot.blend --python-exit-code 1 --python "$skill/scripts/blender_review.py" -- checks.json measured.json
& $py "$HOME/.codex/skills/animation-inspector/scripts/inspect_cut.py" measured.json
~~~

Use a perspective camera. The sampler measures point distances and world motion. Check signed penetration, occlusion, cumulative drift and grip quality visually. Watch full-speed and quarter-speed motion, inspect the transitions using gesture_strip.py, and decode the movie to verify audio, runtime and frame count. Document which shots actually used Blender, which effects were composited and any limitations. Never use a successful setup test as evidence that the final film used a rig or simulation.
