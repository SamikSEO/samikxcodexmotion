# Directing inked characters in motion

Use this guide for original narrative animation. Carry the decisions into any production prompt. Preserve the requested medium, runtime, subject, visual style and sound constraints. The four studies below establish visual techniques. The timing recipes are starting points for new work.

## Four reference lessons

| Study | What was observed | Direct the next shot |
|---|---|---|
| [Porch sequence](https://www.youtube.com/shorts/TeyquR714aM?t=3), approximately 2.75–5.25 s | A foreground hand dominates. A falling silhouette clears the view to a witness who grows from a small figure to a face. | Place the next subject behind the moving silhouette. Clear the occlusion first, travel toward the eyes and let the reaction settle. |
| [Gate sequence](https://www.youtube.com/shorts/92633A3xa6w?t=29), approximately 29–34 s | A fastener, two different reaches, a paw at the fastening, a passing post and an open passage explain the task. | Establish the obstacle and its pivot. Show the physical solution and leave the mechanism changed after the wipe. |
| [The general's order](https://www.youtube.com/shorts/IigjG_pH2vM), sampled during the early command | The finger enlarges toward the lens as the shoulder drives forward and the mouth opens. Folds, nails, beard strokes and an uneven brow stay legible. | Draw or pose an extreme foreshortened hand. Move the collar and sleeve with the shoulder. Keep the speaker's mouth clear during the stressed syllable. |
| [The voyage](https://www.youtube.com/shorts/4pz5ogZprEo), sampled near 4 and 10 s | A close view shows pressure in fingertips and tiny surface detail. A wide ship view establishes scale and a long cast shadow. | Give the clue enough screen area, then widen to reveal its consequence. Preserve the direction of the light and make the location matter. |

Use the existing studies for familiar references. For new links distinguish sampled playback from a full review, and disclose inaccessible clips. Never infer a specific studio rig, lens or production pipeline from the finished frames.

## Before drawing

1. Decide what the viewer should follow at the start and end of each shot. Put a verb, a subject and a visible result on the shot list. For instance, a buyer offers a coin, a seller covers it with a fingertip, then he slides it back. Mark where the gaze changes and when the camera can follow.
2. Establish a near, middle and far plane. Rehearse the scene without captions. Use a background edge as a stable reference for direction and contact. Let movement through depth change apparent size and overlap. Hold on a decision or the instant of impact when movement would obscure it.
3. Plan the last action before locking the narration. For a moral reversal, replay the original choice with a different outcome. Show the recipient's reaction or the changed object afterward. Reserve time for this beat. In a 60-second short, try protecting the last 6–9 seconds and shorten exposition first.
4. For styles used together, give each a role. Let the requested reference lead acting, pace and anatomical clarity. Borrow compatible color, scenery and light from a second style. Use hinged paper figures or fixed profiles only when the user wants that treatment.

## Acting and drawing

- Design distinct three-quarter, front and profile poses. Maintain cheek volume, eyelid overlap and the far eye's narrower width through turns. Draw individual brow shapes, mouth corners, jaw travel, ear position and hair masses. Keep iris direction consistent with the object. Offset a blink from the big expression so the eyes are readable at its peak.
- Use bold graphic shadow planes, tapered contours and a few short strokes at folds, knuckles, nails, hair and stubble. Attach texture to the surface. Keep faces readable against softer backgrounds. A warm practical should light the nearby cheek, wax, fingertips and counter together.
- For a deliberate reach at 24 fps, try eyes on frames 0–3, head and shoulders on 3–7, elbow leading the wrist on 6–14, staggered fingers and opposing thumb on 13–18, then movement under load. Adjust for emotion and mass. Start the release at the fingers and let the arm recover afterward. Scale timing to the delivery fps.
- Track each fingertip and thumb against the prop in the contact view. Check the far fingers disappearing behind it and the near fingers crossing in front. Keep the wrist continuous through the cuff. Move the elbow around the hand when the forearm foreshortens. Check the reverse angle for 3D work. Watch for a palm that passes through the prop when its draw order changes.
- Ground the walk. Hold each supporting foot in world space during stance. Transfer the pelvis across the support, lift the heel, clear the toe, bend the knee and cycle the opposite arm. Offset coat, hair and scarf follow-through. For a turn let the eyes find the destination before the planted pivot. Check for a flipped silhouette or a sliding foot.
- In dialogue, time the visible mouth closures and jaw accents to the actual line. Change the listening character's eyes before cutting away. Mix the contact sound at its transient, leaving room for the response. Use compact yellow captions with dark outlines, clear of eyes, hands and the deciding object unless another caption treatment is requested.

## Review motion before committing to a long render

Generate the hardest action at preview resolution first. Review the anticipation, load, release and reaction at normal speed, at quarter speed and on adjacent frames. For prompts, include these checks for the renderer. Avoid rendering a demo during setup or skill updates.

For an existing constant-rate render, use the local OpenCV Python environment if available. From the installed skill folder in PowerShell, supply a fresh PNG path and the actual zero-based center frames.

~~~powershell
$python = "$env:LOCALAPPDATA/cinematic-skills/venv/Scripts/python.exe"
& $python scripts/gesture_strip.py film.mp4 contact.png 196 210 222 --radius 2
& $python scripts/gesture_strip.py film.mp4 stride.png 426 --radius 4 --step 3
~~~

Gold frame labels mark the selected centers. Inspect every row. The tool samples images and cannot judge the acting. If OpenCV is unavailable, inspect the equivalent source frames directly. No footage needs to be uploaded.

Before delivery, compare full-speed motion with the intended reference beat, inspect adjacent frames around cuts, and watch the ending muted. A valid encode and synchronized audio can coexist with stiff acting. If a beat drags, first identify whether the actor, prop or viewer's attention should move. Avoid adding shake, particles or faster playback to inflate motion.

## The Price of a Flame

Use the [65-second director’s cut](flame/direction.md) as a continuity example. Evaluate performance against the [Cinematic Edition](cinematic/style.md). It uses a skinned Blender cast, custom illustrated 3D heads, animated mouth interiors, joint-bound hand details and a separate ink and compositing pass. Compare shots 3–7 with 24–27 to see how the same people change their gaze, grip and delivery across the reversal. Shots 29–33 pair the returned coin with the speaker, the transfer and the recipient’s response.

### Earlier versions

The early version held side profiles and fixed mitten grips. The revised 24 fps film used custom articulated cel drawings in perspective layers. It did not establish that the reference studio uses that method. For an explicit 3D request keep the skinned 3D workflow.

In the earlier minute-long cut, watch the first payment near 0.93 s, the candle being drawn back at 8.3–8.8 s, and the reversed exchange near 56.1 s. Pavel initially takes the coin. Later another child offers one. Pavel pushes it back, the child lights his taper at about 57.5 s, and both flames are visible afterward. The repeated situation gives the viewer evidence that Pavel changed. Reuse this cause-and-effect structure with new people, stakes and objects.

In the earlier comparison of the paper cut and the ink cut, median absolute frame differences were 1.63 and 5.37. The gate and porch references measured 5.99 and 6.51. These are historical observations over the first minute at about 24 fps, comparing 54 × 96 images on a 0–255 scale. Cuts, text, light and background motion all affect the numbers. Never use them as targets, speed multipliers or proof of natural movement.
