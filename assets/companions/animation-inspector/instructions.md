---
name: animation-inspector
description: "Inspect Blender or Three.js frame telemetry, camera, contacts, synchronization and rendered video."
---
# animation-inspector


Sample evaluated world transforms in meters after IK or updateMatrixWorld. Write UTF-8 JSON and run Python scripts/inspect_cut.py samples.json.
{"fps":24,"frames":[{"frame":0,"camera":[0,1,3],"vfov":38,"planted":{"foot":[0,0,0]},"gaps":{"grip":0},"anchors":{"eye":[0.5,0.3]}}],"sync":[{"frame":0,"seconds":0,"name":"click"}]}
Use zero-based frames, vertical degrees, normalized screen points, signed contact distances, planted names only while locked and cut=true on hard cuts. Investigate exit 1 flags including slide above 7 mm per frame, penetration over 3 mm and separation above 12 mm. Review flagged frames with neighbors. Run scripts/media_check.py final.mp4 using Python with cv2 and NumPy. Inspect intentional holds and black transitions manually. Report missing telemetry and rerun after repairs.


Resolve scripts relative to this skill. Use fresh project output paths and preserve source files.
