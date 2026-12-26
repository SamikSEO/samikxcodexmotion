# Shot preparation and visual review

Run the relevant steps automatically during requested production after reference intake. Respect setup limits, use new project paths and skip production work for questions or maintenance. Resolve scripts from the skill directory. Keep the original scene, cached takes and bundled masters immutable.

## Select a set

Use Lemo's scene and ambience choice and approved environment sheets to choose a compatible set from assets/studio/environments. Use [the twelve locations](story-sets.md) with sunrise, day, rain or night. The four original models and eight locally generated sets support 48 combinations. Rain describes lighting only. Add weather separately when needed.

    blender -b --disable-autoexec INPUT.blend --python-exit-code 1 -P scripts/stage_library.py -- cafe sunrise NEW_STAGE.blend

The new collection includes the set geometry and key, bounce and rim area lights around (0,0,1.5) metres. Keep the project camera. In custom Blender scripts call stage_library.stage(place,look,focus) with the blocking centre. Check scale, textures, ground contact, shadow direction and exposure. The CPU ink renderer uses its own light data. Translate practical locations and palette into the shot lighting pass and compare a still. Blender area lights alone will not change that renderer. Build a new set if the library does not match the brief.

## Prepare each Portrait actor

Complete [directed acting](acting-direction.md) before this pass. Apply these corrections to the resulting working scene, keeping the body blocking and beat sheet for future revisions.

After retargeting, dialogue and blocking, apply to a fresh unprocessed copy. For multiple actors use successive output files. Use exact collection and prop object names. The study grip targets the upper counter lip Joinery.036. The panel below ends before the fingertip contact zone.

    blender -b --disable-autoexec INPUT.blend --python-exit-code 1 -P scripts/performance.py -- Mae-Portrait NEW_TAKE.blend --prop Joinery.036 --hold 20 28

Omit --prop and --hold when there is no grip. Use --side Left or --side Right for one hand. Use --skip-face or --skip-dynamics for an already processed layer. Rebuild from the pre-bake scene whenever timing changes.

- Twelve corrective shapes react to paired smile, cheek, press, purse, brow, squint and frown inputs. Animate those underlying expressions and retain separate eye and mouth timing. These masks fit Portrait head coordinates. Refit the masks for a different face layout. Review combined extreme expressions and lip closures.
- For contact, pose the wrist, thumb and proximal fingers first. Use an outward-facing, closed mesh prop, metre units and unconstrained quaternion finger controls. The solver searches local distal rotations against evaluated world triangles on each hold frame. It rejects initial errors above 12 mm and residuals over 1 mm. Use performance.grip(group,prop,start,end,sides=('Left',),digits=('Thumb','Index')) for a pinch after fitting the thumb. Verify sliding, intersections outside the sampled pads, contact normals, knuckles and transitions into and out of the hold. Adjust the wrist or fingers and rerun if needed.
- Bake the default hair and collar pass after locking body motion. Three coupled sections per mesh respond to world acceleration with pinned roots and bounded tip travel. Existing shape animation remains active. The default pass then resolves contacts on the individual Ink strand and Filament meshes after the cloth bake. It checks between strands using segment capsules and samples each moving ring against nearby evaluated face, hand, wardrobe and generated garment surfaces within 12 mm. The first ring stays attached. Contact_* shape keys are additive corrections. The solver samples whole frames and does not cover deep penetrations, subframe tunnelling, self-knots or every hair within a painted lock. Projection counts are diagnostics, not proof of zero residual contact. Reblock or correct unresolved overlaps. Use --skip-dynamics only when both passes are already final. Inspect eyebrows, cheeks, shoulders and painted highlights during turns. Correct clipping in the source and rebake.
- For a new Portrait outer layer, choose --garment cape, apron or overskirt (a front panel only) and --fabric silk, linen, wool or leather. Use one generated panel per take. Match the approved wardrobe instead of adding an unrelated layer. The generator samples rest wardrobe depth, creates UVs, dye, folds, graded pins and rig attachment, then bakes against the existing wardrobe and adds smoothing and thickness. Adjust colour, clearance, fasteners and cut to the design. Check that the seam meets the body and no sleeve or hand crosses the panel. These patterns assume the bundled rig proportions. Example

      blender -b --disable-autoexec INPUT.blend --python-exit-code 1 -P scripts/performance.py -- Mae-Portrait TAKE.blend --garment cape --fabric wool

- For other loose clothing, model a separate subdivided mesh, apply scale, grade a pin group from fixed seams to free edges and provide an animated mesh collider. Keep fitted clothing skinned. Never simulate the combined face and hands. Match mesh density to the test swatch because mass is per vertex. Start clear of the collider and include settling frames.
- Example for a prepared scene, replacing names with actual objects

      blender -b --disable-autoexec INPUT.blend --python-exit-code 1 -P scripts/performance.py -- Mae-Portrait TAKE.blend --wind 0.6 0 0 --panel Cape Pins wool TorsoProxy

  Wind is optional constant world acceleration in scene units per second squared for locks and collars only. Use Blender force fields for loose panels. Repeat --panel for independent panels. Choose silk, linen, wool or leather as a starting point. The command bakes native cloth with self-collision and checks cache status. Reopen the working copy and verify playback, pinned seams, drape, contacts and settling before final approval. Rebake after any timing, topology or collider change. If the required panel is missing, prepare it before proceeding.
- Run blender -b --factory-startup --disable-autoexec --python-exit-code 1 -P scripts/check_secondary.py to check motion and swatches in memory. Run the same command with scripts/check_wardrobe.py for strand contacts and generated garments. Neither check approves a shot visually.

## Portrait anatomy

The performance.py command now adds 32 bone-driven shape keys automatically. Run it on an independent Portrait copy after blocking and before final grip and fabric work. Use --skip-anatomy only for an existing approved layer or a different rig with equivalent reviewed anatomy. Rebuild from a fresh working copy when changing topology or rest proportions.

- Each hand gets two knuckle regions per digit, tapered extensor ridges for the four fingers and wrist contour support. The masks exclude all vertices with positive distal finger or head weights. Grip and facial checks still apply.
- The fitted wardrobe responds over each shoulder, upper arm, elbow, hip and knee. These shapes follow joint swing and exclude pure axial twist. The combined local offsets are capped at 2.8 mm on the hands and 6 mm on fitted clothing in the metre-scale rest model. They do not alter bone lengths, motion curves or character proportions.
- Use the approved reference sheet to judge proportions. Review flexion, extension, silhouette, sleeves, knee direction, support foot, finger contact and the weight shift at the actual camera angle. Correct blocked motion and skinning when necessary. Hold on clipping, collapsed joints, inflated contours or sliding contact. Preserve drivers or bake them when transferring to another renderer.

Run blender -b --factory-startup --disable-autoexec --python-exit-code 1 -P scripts/check_anatomy.py to exercise the cast in memory. This checks geometry and drivers without rendering. It cannot approve visual realism.

## Compare actual shots

Use the real reference and a matching action interval. Align by action onset. Select an unobstructed normalized x y width height region when captions or unrelated motion interfere. Use constant frame rate sources. Compare asynchronously recorded clips by elapsed seconds.

    python scripts/reference_motion.py REF.mp4 TAKE.mp4 NEW_REPORT.json --ref_time 0 --take_time 0 --seconds 1.25 --roi 0.1 0.12 0.8 0.7

Read the JSON review_seconds offsets and peak_motion_lag_s. Check flagged beats and adjacent frames for motion speed, lighting, contrast and edge density. Motion is the 90th percentile of optical flow magnitude at 180 × 320. Positive lag means the candidate peak occurs later. Camera moves, cuts, subtitles and different staging can dominate these measurements. For matched versions also run acting_compare.py. With a prior version, compare each version against the same reference interval. Review the eyes, grip, body mechanics and timing visually and retest after corrections. Metrics cannot approve art. Do not generate a comparison reel by default.
