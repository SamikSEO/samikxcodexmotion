# Samik Creator and motion references

For a new production, use the local library under ~/Documents/Codex/SamikMotion or SAMIK_MOTION. Work on a fresh project copy. The tools and third-party datasets stay local. On another PC check paths first and report missing components. Do not silently change identities or promise identical output from a sheet.

## Preflight and discovery

Use [portable production](portable-production.md) first. For a missing CMU library when motion is needed, use the authorized motion_setup.py --fetch workflow before searching. The optional desktop Asset Browser entry and MPFB/Rokoko setup are independent checks. A missing entry does not prevent loading a collection from disk. On fresh machines use the bundled Flame.blend cast for recurring identities.

Run these in PowerShell with the installed skill path. Use the installed Blender and Python paths if different.

```powershell
$s = "$HOME/.codex/skills/samikxcodexmotion"
$d = "$HOME/Documents/Codex/SamikMotion"
if ($env:SAMIK_MOTION) { $d = $env:SAMIK_MOTION }
$p = "$HOME/AppData/Local/cinematic-skills/venv/Scripts/python.exe"
$b = "C:/Program Files/Blender Foundation/Blender 5.3/blender.exe"
$m = "$s/scripts/motion_library.py"
& $p $m status
& $p $m find walk | Select-Object -First 10
& $b -b --python-exit-code 1 -P $m -- verify
```

Run Blender verification for new sessions or changed setups. For a prompt or exact film copy skip software checks. A missing add-on does not preclude native Blender animation. Document the actual route.

## Cast

Search Creator/Cast and the skill shelf before generating. Use approved versioned masters for recurring characters. For Anya, Pavel and Misha use the Cinematic Edition project's original controls until a matching standalone cast version passes review. ActorBase-v1 is an MPFB starting rig. CMUBase-v1 is the simpler motion study rig. Neither represents a finished cast member.

For Flow references, anchor identity to one approved three-quarter portrait. Compare neutral front, profile, back and full-length A-pose in identical clothes and light. Check facial asymmetry, proportions, hands, seams and silhouette. If available study short locked-camera speech and reach/grip/release takes, then a matched environment frame. Resolve drift against the approved portrait. Build actual geometry, materials, deformation, eye controls, expression shapes, fingers and speech poses. Test a close-up and an interaction before long renders.

Append a versioned collection using Blender Asset Browser > Samik Creator or call the helper in a Blender production script. Save the working file explicitly. For example

```python
import runpy
from pathlib import Path
motion = runpy.run_path(str(Path.home()/".codex/skills/samikxcodexmotion/scripts/motion_library.py"))["run"]
motion("load", "ActorBase-v1")
```

After approval, place every dependency in one self-contained collection such as Mira-v1. Clear shot animation from the master copy only. Keep facial drivers and rig constraints. In a disposable copy run motion("publish", "Mira-v1"). Reopen via load in a clean scene and check skin, eyes, controls, scale and materials before reuse. Increment the version for changes. Keep the GLB shelf export optional.

## Performance

- Search cmu by action, then inspect the BVH clip. Review cmu/READMEFIRST.txt for source and credits. Four example armatures and actions live in Creator/Motions. For additional IDs run & $b -b --python-exit-code 1 -P $m -- source 02_02 once per new ID. Source imports use 24 fps with timing preserved. Trim calibration poses, check actual height and ground plane.
- Map the source skeleton to the actor using Rokoko Retargeting when available or Blender bone constraints and visual baking. Match rest axes, scale root travel, bake on a duplicate, plant feet, anchor grips, adjust wrists and preserve breath. Refit for children. Never assign incompatible raw action channels blindly.
- For authorized original footage use capture/Scripts/freemocap.exe or capture/Scripts/python.exe with MediaPipe Tasks and models/{face_landmarker,hand_landmarker,pose_landmarker_full}.task. Track only supplied or authorized material. Do not start recording by default.
- For dialogue use Rhubarb-Lip-Sync-1.14.0-Windows/rhubarb.exe -f json -o cues.json dialogue.wav, with -r phonetic for non-English. Map timed cues to actor-specific lip, cheek and jaw controls. Inspect consonant closures, silence, eye leads and hand contact frame by frame. Review playback at speed.
- Keep research-lafan1 outside production searches, training and released animation. Ubisoft distributes it under CC BY-NC-ND 4.0. Keep downloads, performances and local datasets out of skill sync.
