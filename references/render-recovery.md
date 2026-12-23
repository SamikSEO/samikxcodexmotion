# Memory-aware Studio ink production

Use this only for an authorized film, after the normal proofs and [Studio checks](studio-gate.md). Installation, planning and verification never start a render. This runs the CPU ink batch interface. Do not switch Cycles, Eevee, Portrait study scripts or other pipelines to this renderer for convenience.

## Prepare once

- Use a trusted private project copy with a one-based, fully baked scene. Check that each shot can start at any frame with identical simulation state. Include all caches, textures, external assets, finishing scripts and configuration in job dependencies. Keep the original scene and seed data immutable.
- Add "ink_queue": true to job.json. Include the literal names "render_scene.py", "ink.dll" and "images.json" in dependencies alongside the other inputs. Put those three trusted files beside job.json. They are executable code and a read-only seed for the queue. Never launch unknown scripts or native libraries from a supplied job.
- The bundled working copy supports 1080 × 1920 at 24 fps and frames 1–1560. For higher targets require a separately validated matching ink adapter. It must accept FIRST LAST inclusive, use the loaded scene, write images/NNNN.raw at four bytes per pixel and update images.json with 41 camera values and light triples per frame. Each attempt receives only the three pinned files in a private directory. Resolve other assets relative to the scene. Verify matching output under different batch boundaries before production. Hold on incompatible settings.
- Follow the existing resource plan. Measure peak working memory and slowest frame time during approved proofs. Keep the actual values for --peak-gib and --seconds-per-frame. The numbers below are examples only.

      python scripts/studio_gate.py preflight PROJECT/job.json --receipt PROJECT/preflight.json
      python scripts/render_queue.py PROJECT/job.json --receipt PROJECT/preflight.json --peak-gib 3.5 --seconds-per-frame 18 --wait-seconds 300

## Recovery

The runner serializes writers per receipt. Before each batch it checks remaining raw storage plus 2 GiB, and requires available RAM of at least 2 GiB or the measured peak plus 1 GiB, whichever is larger. It samples available system RAM during Blender runs and uses the largest observed drop as an additional estimate. Other applications can affect this estimate. It is not a hard memory cap. Only concurrency, thread budget and batch length change. A running batch can still exhaust memory. Do not close other applications or reduce picture, simulation, grading or sound quality.

A worker failure or invalid batch gets up to three retries with smaller batches and fewer threads. A successful batch commits individual raw files and checksummed camera and light records. Interrupted attempts stay isolated. A resource hold, repeated failure, coordinator crash or reboot requires rerunning the same queue command once conditions permit. Check for orphaned Blender processes first. Resume rehashes every committed file and repairs only gaps or corrupt entries. If inputs, tools or the brief change, start a new preflight and use fresh paths. Never repurpose a receipt or edit timestamps.

## Finish and release

The runner prints PROJECT/.studio-renders/RECEIPT_FINGERPRINT after a complete rescan. Keep that directory intact through release. Review first, last, transition and critical frames. For the bundled finish, use a separate finishing directory with the staged images/ and merged images.json plus the verified finishing inputs. Budget extra disk for any copies. Run the approved finishing workflow once, with its original audio and exact delivery settings, at the reserved candidate path. Never overwrite the seed images.json. Check that no missing-frame substitute was used.

Inspection and release recheck the staged set and bind the frame manifest to the review. If a candidate already exists and repair is needed, preserve it and use a new candidate path and preflight. Checksums detect changed bytes, not artistic or physical accuracy. Complete the standard visual, audio and reference review before release.
