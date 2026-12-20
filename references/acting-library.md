# Performance library

Keep the Cinematic Edition master and all approved identities intact. These are candidates, not approved replacements. Consult assets/acting/cast.csv and assets/acting/takes.csv during cast and action selection after intake. Use only the relevant resources. Skip generation for setup checks. Resolve scripts from the main skill root.

## Current cast and speech

Use [Portrait direction](portrait-direction.md) and scripts/portraits.py first. For a new performance use scripts/portrait_actor.py. Do not substitute the earlier builder if a portrait fails validation. Restore the verified scene or follow the quality-preserving fallback process. The old five studies and reel commands below are explicitly requested legacy diagnostics only.

## Legacy v1 cast and speech

There are twenty Studio52 variants derived from six adult mesh families, with geometry edits, acting notes and 52 bones. Match the approved silhouette and reference first. Generate a missing cast member with the following command, using a new project-local directory. Omit --actor only when building the whole series.

    blender -b --factory-startup --disable-autoexec --python-exit-code 1 -P scripts/acting_cast.py -- NEW_FOLDER --actor Nella

Append the named collection such as Nella-v1 from its .blend library. Retain controls, weights, wardrobe and armature. The builder checks five evaluated deformations. The JSON sidecar records measurements and a checksum. Check likeness, eyelid intersections, jaw, teeth, gaze, hair, hands and silhouette in motion before adoption. Promote only approved assets to the personal Cast folder. Existing names are never overwritten.

In Blender import acting_cast from scripts. Call pose(collection.all_objects, weights, frame) with a dictionary of control weights for each key pose. Compose a single dictionary per frame because pose resets unmentioned controls. POSES includes eight expression and blink presets and Rhubarb A through H plus X. Use actual dialogue cue times and combine speech shapes with independent upper-face acting. Preserve closed lips for M/B/P. Move gaze first, stagger blink sides, then involve neck, shoulders and breathing. Limit extreme weights if shapes intersect. These are art controls, not a clinically calibrated facial action coding system.

## Motion

The 200 selections include 32 two-person pairs. Source data from the Carnegie Mellon Graphics Lab Motion Capture Database, with BVH conversion by Bruce Hahne. See the pinned CMU checkout and READMEFIRST.txt. Preserve source credit. Use Python with NumPy.

    python scripts/acting_motion.py --find comfort
    python scripts/acting_motion.py NEW_TAKES --clip 22_04

A single take automatically includes its partner. Omit --clip for the full library. The builder removes the calibration frame, unwraps Euler angles, filters and resamples at 24 fps. It preserves paired origins and reports peak root speed. Retain the original BVH for calibration. In Blender import the prepared BVH at scale 0.0564444444 with 24 fps, no second time conversion. Retarget the source to the matching rig with calibrated rest axes and visual baking. Refine foot plants, gaze, grip, fingers and interactions shot by shot. These are cleaned source takes, not finished animation on each cast member.

## Regression review

Use matched framing, crop, duration, fps, audio timing and lighting. Run with Python, NumPy and OpenCV.

    python scripts/acting_compare.py BASELINE.mp4 CANDIDATE.mp4 NEW_REVIEW

Inspect review.json and peak.png (source, candidate, amplified difference). The measurements show brightness, contours and change between frames. They cannot infer anatomy, contact accuracy or artistic quality. Use animation-inspector for those contact and motion checks. Always inspect poses and transitions by eye. Hold approval for unverified changes.

## Five short expression tests

For dedicated testing only, build the cast, compile the trusted portable project's ink.c as documented, then use absolute paths below. The renderer produces approximately 4 GB of raw frames. Use a licensed local font.

    blender -b --factory-startup --disable-autoexec --python-exit-code 1 -P scripts/acting_proofs.py -- CAST_FOLDER INK_LIBRARY NEW_RAW_FOLDER films
    python scripts/acting_reel.py NEW_RAW_FOLDER FONT_FILE

Nella tests doubt turning to relief. Oren tests resolve giving way to loss. Ruth tests recovering composure. Silas tests recognition and relief. Mae tests a surprised jaw opening. Each study lasts 96 frames and uses an identical diagnostic setup. Check the painted eyes, lip seal and jaw during each transition. These silent tests isolate face and camera motion. They do not qualify the cast for final shots. Before production require complete scene tests of dialogue, reaching, transfer of weight, two-person contact and wide staging as well as the existing final quality gates.
