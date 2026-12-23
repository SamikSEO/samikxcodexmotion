# Studio release contract

Local Codex and Claude Code default to Studio. This gate applies to newly produced Studio films. It does not authorize rendering during installation or require a demo for a planning request. The verified exact-copy path remains separate. For unsupported formats, unavailable tools, non-Blender projects or missing evidence keep final delivery on HOLD until equivalent checks are implemented and verified. Never silently change the requested medium.

This is a local workflow with a guarded release command. Other programs can still copy files. It cannot force an unrelated assistant to comply, prove artistic equivalence, authenticate a reviewer or prove a file came from a particular scene. Use an independent visual review for high-stakes acceptance. Do not edit tests to make a job pass.

## Setup and preflight

Run from the Studio root with the production interpreter, Python 3.10+. During installation use only the asset checks, dependency discovery and the shelf check. No rendering, acquisition of motion packs or paid services.

    python scripts/studio_gate.py assets
    python assets/studio/shelf.py check

Use the existing fallback policy for providers. Verify the actual renderer, compiler, licensed fonts, dependencies and target device before production. Check any optional tool selected for the job with its own verification command. The asset check alone cannot qualify a tool. Use the trusted portable ink pipeline for the house look. Preserve originals, work on copies, and inspect earlier frames or approved material when available.

For compatible Studio ink jobs use [memory-aware rendering and recovery](render-recovery.md). Add "ink_queue": true and the required dependencies before preflight. Inspection and release verify the staged frames and metadata.

For every speaking actor follow [recorded dialogue validation](acting-direction.md#recorded-dialogue-validation). Preflight compares the animated controls to the recording. Inspection and release also check the final mix. Recreate receipts after a skill upgrade.

For an actual new film, prepare job.json in a writable private project directory. Resolve all media paths relative to that file. Use only trusted local files. The example describes the Nella study after solving against its upper counter lip. Replace its values with the real brief, actual object names, timing, approved reference clip and project dependencies. Do not include secrets. A reference is a comparison input, never the candidate itself.

```json
{
  "edition": "Studio",
  "brief": "Nella hesitates over the counter, then recognizes a customer.",
  "scene": "Nella-corrected.blend",
  "dependencies": ["ink.c", "lighting.json"],
  "candidate": "internal-v1.mp4",
  "width": 1080, "height": 1920, "fps": 24, "frames": 72, "audio": false,
  "shots": [{
    "first": 1, "last": 72, "reference": "approved-reaction.mp4", "ref_time": 0,
    "actors": [{
      "rig": "Nella | Studio52", "face": "Face_and_hands",
      "acting": true, "speaking": false, "controls": ["jawOpen", "smileL", "blinkL"]
    }],
    "holds": [{
      "mesh": "Face_and_hands", "prop": "Joinery.036", "first": 20, "last": 28,
      "groups": ["LeftHandIndex3","LeftHandMiddle3","LeftHandRing3","LeftHandPinky3",
                 "RightHandIndex3","RightHandMiddle3","RightHandRing3","RightHandPinky3"]
    }]
  }]
}
```

- Match the actual brief and the full edited timeline. The default is 1080 × 1920 at 24 fps. Higher targets must stay higher throughout. Native deliverables below this floor require a separate user-directed export and cannot earn this Studio pass. Include all external shot inputs, compositing files, audio and renderer configuration in dependencies. Keep them stable until release. Use one-based inclusive output frames with complete coverage and at least two frames per shot. Keep one Blender camera timeline for this gate.
- Choose a corresponding reference interval for every shot at ref_time seconds. Verify the reference can be decoded for the shot duration. Use the authorized reference supplied for the brief and approved takes. Compare against Mae's packaged study, cast sheet and previous version visually in addition to these metrics. Optional roi is normalized x, y, width, height. Do not crop away defects.
- List every visible performer, actual controls, all grip intervals and all relevant finger groups, including thumb when contacting. Map alternate speech controls with jaw. For a deliberately still face set acting false and give still_reason. For an empty actors or holds list include a specific no_actors or no_holds reason on the shot. A scene with contact must never use an empty list. Check the manifest against the shot list and image. Software cannot find undeclared actors or omitted holds reliably.
- Use closed, outward-facing mesh props with correct normals. Finger pads use vertex weights over 0.48 and topology-preserving deformation. The gate measures the nearest signed distance for each group, including penetration, on every hold frame. Require ≤1 mm. Refine the hand pose, solve using scripts/performance.py and retest. Inspect slipping, the far side, knuckles, release, cloth, foot plants and anatomy visually.

## Required sequence

Use unique filenames for each attempt. No final video is created by the first two commands.

    python scripts/studio_gate.py preflight job.json --receipt preflight-v1.json

This checks available RAM and staging capacity, the bundled assets, Blender 5.3.1 or newer, a live Mae regression, scene range, camera, facial animation and contacts. No clearance on missing evidence or nonzero exit. After a pass produce the requested film with the same inputs at the reserved candidate path. Never touch timestamps, substitute earlier footage or publish this internal candidate.

    python scripts/studio_gate.py inspect job.json --receipt preflight-v1.json --report inspection-v1.json

Inspection repeats checks, verifies the receipt, actual raster, timing, complete decode and audio, then compares motion, luma, contrast and edge density on every shot. Exit 2 with a new inspection report means HOLD pending visual review. Any error without a report also means HOLD. Flags identify evidence to review, not an automatic art score.

Copy only the review_template object into a separate review-v1.json. Leave the fingerprint unchanged. Watch the candidate with the reference at original speed and inspect flagged frames, turns, contacts and cuts at quarter speed. Compare the approved actor silhouette, actual acting and finished ink lighting. Listen for lip closures, sound perspective and sync when audio is required. Record the real reviewer, an observation in every category per shot, and a specific reason for any inapplicable area. Never invent observations. Enter reviewed_flags as the reviewed frame numbers in the supplied order and explain dispositions in flag_resolution. Any actual defect, uncertainty, unreviewed flag or missing evidence leaves decision HOLD. Repair and repeat from preflight with fresh paths. Only after all issues are closed set each shot and overall decision to PASS and unresolved to an empty list.

    python scripts/studio_gate.py release job.json --receipt preflight-v1.json --review review-v1.json --output approved-v1.mp4

Release rechecks the inputs, candidate and evidence. It requires a fresh destination with the same extension on storage supporting a Windows rename or a POSIX hard link. Only an exit 0 from release plus the printed PASS and candidate checksum allows final delivery. Do not substitute another file. Report the measured checks and residual artistic limitations. Keep reports local.
