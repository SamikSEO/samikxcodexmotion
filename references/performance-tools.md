# Shot preparation and visual review

Run the relevant steps automatically during requested production after reference intake. Respect setup limits, use new project paths and skip production work for questions or maintenance. Resolve scripts from the skill directory. Keep the original scene, cached takes and bundled masters immutable.

## Select a set

Use Lemo's scene and ambience choice and approved environment sheets to choose a compatible set from assets/studio/environments. Available locations are flat (domestic interior), classroom, cafe and street. Combine any with sunrise, day, rain or night. These sixteen combinations use four distinct modeled locations. Rain describes lighting only. Add weather separately when needed.

    blender -b --disable-autoexec INPUT.blend --python-exit-code 1 -P scripts/stage_library.py -- cafe sunrise NEW_STAGE.blend

The new collection includes the set geometry and key, bounce and rim area lights around (0,0,1.5) metres. Keep the project camera. In custom Blender scripts call stage_library.stage(place,look,focus) with the blocking centre. Check scale, textures, ground contact, shadow direction and exposure. The CPU ink renderer uses its own light data. Translate practical locations and palette into the shot lighting pass and compare a still. Blender area lights alone will not change that renderer. Build a new set if the library does not match the brief.

## Prepare each Portrait actor

Complete [directed acting](acting-direction.md) before this pass. Apply these corrections to the resulting working scene, keeping the body blocking and beat sheet for future revisions.

After retargeting, dialogue and blocking, apply to a fresh unprocessed copy. For multiple actors use successive output files. Use exact collection and prop object names. The study grip targets the upper counter lip Joinery.036. The panel below ends before the fingertip contact zone.

    blender -b --disable-autoexec INPUT.blend --python-exit-code 1 -P scripts/performance.py -- Mae-Portrait NEW_TAKE.blend --prop Joinery.036 --hold 20 28

Omit --prop and --hold when there is no grip. Use --side Left or --side Right for one hand. Use --skip-face or --skip-dynamics for an already processed layer. Rebuild from the pre-bake scene whenever timing changes.

- Twelve corrective shapes react to paired smile, cheek, press, purse, brow, squint and frown inputs. Animate those underlying expressions and retain separate eye and mouth timing. These masks fit Portrait head coordinates. Refit the masks for a different face layout. Review combined extreme expressions and lip closures.
- For contact, pose the wrist, thumb and proximal fingers first. Use an outward-facing, closed mesh prop, metre units and unconstrained quaternion finger controls. The solver searches local distal rotations against evaluated world triangles on each hold frame. It rejects initial errors above 12 mm and residuals over 1 mm. Use performance.grip(group,prop,start,end,sides=('Left',),digits=('Thumb','Index')) for a pinch after fitting the thumb. Verify sliding, intersections outside the sampled pads, contact normals, knuckles and transitions into and out of the hold. Adjust the wrist or fingers and rerun if needed.
- Hair locks and collar surfaces get keyed damped spring inertia from their attachment accelerations in addition to existing art-directed motion. Tune overlap and watch for penetration. This approximates movement of grouped locks. For flowing garments create a separate subdivided panel with graded pin weights, then call performance.cloth(panel,'Pins',[body_proxy],start,end) before sequential evaluation and cache baking in the working scene. Check collisions and drape before approving. Keep fitted clothing skinned. Never apply cloth to the combined face and hand mesh.

## Compare actual shots

Use the real reference and a matching action interval. Align by action onset. Select an unobstructed normalized x y width height region when captions or unrelated motion interfere. Use constant frame rate sources. Compare asynchronously recorded clips by elapsed seconds.

    python scripts/reference_motion.py REF.mp4 TAKE.mp4 NEW_REPORT.json --ref_time 0 --take_time 0 --seconds 1.25 --roi 0.1 0.12 0.8 0.7

Read the JSON review_seconds offsets and peak_motion_lag_s. Check flagged beats and adjacent frames for motion speed, lighting, contrast and edge density. Motion is the 90th percentile of optical flow magnitude at 180 × 320. Positive lag means the candidate peak occurs later. Camera moves, cuts, subtitles and different staging can dominate these measurements. For matched versions also run acting_compare.py. With a prior version, compare each version against the same reference interval. Review the eyes, grip, body mechanics and timing visually and retest after corrections. Metrics cannot approve art. Do not generate a comparison reel by default.
