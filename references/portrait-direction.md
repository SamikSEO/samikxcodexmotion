# Portrait cast and finishing

Use these twenty editable characters as the default visual and technical standard for new people. The original Cinematic Edition remains the guide for the environment, story, camera language, sound and continuity of returning characters. Keep an approved identity or a supplied Flow turnaround ahead of an approximate library match. Use the user's reference for acting and timing. Never copy a reference character into a new story.

## Pick and reuse

Read assets/acting/portraits/index.json for roles, habits, collections and SHA-256 values. Inspect [the cast sheet](../assets/acting/portraits/cast.jpg). Resolve commands from the skill root with absolute project paths. Run Python scripts with the production interpreter and Blender scripts in Blender 5.3.1 or a tested compatible version. Skip any rendering on setup, status or maintenance requests.

    python scripts/portraits.py --actor Mae
    python scripts/portraits.py --actor Mae --copy NEW_STUDY_FOLDER
    blender -b PROJECT.blend --disable-autoexec --python-exit-code 1 -P scripts/portrait_actor.py -- Mae NEW_PROJECT.blend

The copy contains a complete silent 72-frame study at 24 fps, including the original counter, camera and keys. The named collection Mae-Portrait contains just the rig, wardrobe, face, eyes, hair and accessories. Append with portrait_actor.py for new shots. It clears the study action and restores neutral keys by default. Add --keep-action only when adapting that performance. Never overwrite the supplied project. Append different actors to successive working copies. Match scale, align the root and rebuild prop contacts before staging.

Use the actor's expressions as a starting range. Drive the face and illustrated lid, iris and brow objects together. When blinking, match face blinkL and blinkR to close and irisClose on the eye meshes. Inspect shift, strain and lift where present. Lead the head with gaze, offset the shoulders, change breath and posture by intention and vary the blink length. Use jawOpen, purse, cheek, press and smile controls with the actual line timing. Check lip closures and articulated hands in motion. The source studies have no recorded dialogue.

## Tailor new identities

Start from the closest compatible rig or build from the approved sheet. Sculpt brow ridge, cheek volume, nose bridge and projection, jaw angle, chin length, lip width and eye spacing independently. Apply rest edits to every facial shape key and the associated iris, lid, catchlight and brow surfaces. Recheck eye closures, teeth, glasses, lip pigment, neckline and ear attachments. Compare two uncolored silhouettes and three-quarter faces before accepting a new design. The twenty variants share topology and a test gesture. Change the gesture and body proportions to fit the new role.

For hair, build a coherent crown with separate tapered locks, contour lines and restrained glints. Keep the roots stationary. Key the fan, ripple, inward, sway and return channels on delayed groups, then settle. Use less travel for cropped hair. These are sculpted secondary-motion keys, not a physics solver. Inspect collisions during turns.

## Check contact and finish

This plane regression is a baseline only. The [Studio gate](studio-gate.md) independently evaluates distance to actual prop surfaces. Use a corrected working copy when a master misses a finite edge.

    blender -b --factory-startup --disable-autoexec --python-exit-code 1 -P scripts/portrait_check.py -- Mae

Omit the actor to validate all twenty. This samples motion and the eight non-thumb distal groups against the study counter at y = -0.455 m on frames 20 through 28. Require under 1 mm peak plane deviation in that test. For changed shots replace the plane with evaluated prop geometry, measure contact and sliding through the hold, check thumb opposition, visible knuckles, fingertip overlap, release and wrist balance. Never transfer the old constraint blindly.

Use the trusted ink.c from the verified [portable production package](portable-production.md). Build locally for the target host. Blender F12 alone omits the ink pass and color treatment. For an explicitly requested study frame range use the working copy and the locally compiled library.

    blender -b --disable-autoexec STUDY.blend --python-exit-code 1 -P scripts/portrait_ink.py -- ABSOLUTE_INK_LIBRARY NEW_RAW_FOLDER 10 10
    python scripts/portrait_grade.py NEW_RAW_FOLDER NEW_PNG_FOLDER

Frames are inclusive and one-based. The study renderer uses a fixed vertical 48 mm lens, 36 mm sensor, two world lights and the counter focal plane. For new scenes adapt these positions, focus, occlusion and light cues to the shot in a project copy of the renderer. Preserve ink separation, warm skin highlights, restrained background blur and hand detail. Match a study still before approving a different renderer. Use 1080 × 1920 at 24 fps unless the brief changes it. Check adjacent frames, emotional readability, identity, contact and the delivered dimensions. Compare against the cast sheet and supplied reference. No automatic reels or comparison videos. Produce only requested deliverables.
