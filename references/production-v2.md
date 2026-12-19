# Directing an original short with the V2 example

Use this with a new premise, a new set and new characters. The reference study records observations. The scene code and numerical settings are our own choices. The seven Shorts cannot tell us the studio’s exact lenses, software, shaders or light levels.

## Build one convincing interaction first

Find one action in which the character changes the world. A useful test lasts three seconds. At 24 fps, use frames 0–9 for the preceding look, 10–24 for the reach, 25–30 for contact, 31–43 for resistance and transfer, 44–52 for the object settling, 53–71 for the reaction. Change those numbers to suit the weight. Light the action from a practical source. Capture the contact from the delivery camera and from the side. If the index floats or the palm clips the prop, solve the socket transform before adding any camera effects.

Make two more proofs. A close shot must read the direction of the eyes and the difference between thinking and deciding. The wide must show both feet or a seat bearing the character’s weight, plausible room scale and a secondary actor who has something to do. Check three stills per proof and one slow playback. Preserve the strongest pose as a reference when building other shots.

## Use the right parts of the example

Start in a copy of assets/eleven-v2. Read its README and search film.mjs for the names below. Keep scene coordinates and scale consistent within an action. The example stages isolated insert shots at their own scales. If actors will walk from one area into another, build those areas to a common metre scale.

| Need | Code to inspect | What changes on the next film |
| --- | --- | --- |
| A distinctive face | head, paintFace, root.act | Redraw the contours, features, hair, eyebrow offsets, palette and profile. Change the UV projection to suit the model. Inspect extreme turns. |
| A restrained expression | blinks, nell.head.act, operator.head.act | Specify a target, saccade, head delay, jaw shape, thought and hold. Paint phoneme shapes for dialogue that fills the frame. The demo uses an amplitude envelope with a jaw deformation. |
| A real walking costume | assets/tom.glb, source/tailor.py, gait | Adjust the leg lengths, neutral pose, stride, material and center of gravity together. The GLB is a headless costume. The renderer attaches the head. |
| A seated or planted interaction | sitAt, link, pressLid | Build the new contact path from the actual support and hinge. Keep a fingertip at its contact point until release. The insert hand and seated body are separate performance rigs. |
| A focus handoff | draw at 11.81–14.50 s, finish | Decide which object should resolve first. Move the camera on the action, then pull focus. The depth pass uses camera near 0.01 and far 100. Update the reconstruction equation if these change. |
| A motivated time jump | band, shower, outside, glints | Design a new landmark that visibly dates the change. Maintain the direction of the action before and after. |
| A repeated sound | mix.py, script.json and audio-data.mjs | Plant an original sound, leave a quiet window and replay it with changed meaning. Realign the cues and redraw lip shapes when a voice changes. |

## Frame matching

For each useful beat of a supplied clip, record the times immediately before the motion, at peak speed, at contact, at stabilization and after the reaction. Measure the lead's eye position as fractions of the screen width and height. Record subject height, foreground edge, silhouette, contrast, incoming light direction and which edge is in focus. A shift in the relative size of near and distant objects signals a camera move. Uniform enlargement alone cannot prove a dolly. Preserve the motion relationship and make original staging decisions. Document estimates as estimates.

Compare an original proof at 360 × 640 with its target composition. A practical first pass aims to place chosen eye and prop anchors within 5% of the intended frame dimension and the planned impact within one frame of its cue. Tune those tolerances for the scene. If the eye lands on the wrong object, adjust value, occlusion, hold length or focus before adding more detail.

Use camera-takes.json for numerical examples. Each array index is a frame at 24 fps. The quaternion order is x, y, z, w. The target supplies an eyeline, the quaternion includes the roll. The replay helper in scripts/takes.mjs applies a sample with no interpolation. Copy or transform a short interval only when the new staging supports that path. When retiming, convert each shot to local progress and resample position, target and quaternion within its own bounds. Cut cleanly to the next shot.

## Finish and verify

Run the time checks in scripts/check-takes.mjs with Node. This checks coverage and numeric camera data. Inspect actual rendered frames too. Scrub in reverse, revisit three story frames, compare them with a linear render and inspect all cuts in a five-frame strip. Temporarily hide captions. Listen without picture. Then watch the phone-size export and check key text, eye focus and fingertips. Confirm actual resolution, frame count, duration, codec and audio stream. State which tests were performed and report any remaining defects.

The sample uses procedural scenery, synthetic voices and stylized backgrounds. When a brief demands photorealistic surroundings, use licensed high-resolution scans, calibrated material maps, measured light probes, contact shadows and depth-matched plates where appropriate. Keep model provenance with the project. A toy-like set does not become photoreal through extra bloom or grain.
