---
name: asset-forge
description: "Create reusable GLB variants, prepare original Blender assets and register approved models in Zelva."
---
# asset-forge


Search the Zelva shelf first. Run Python scripts/forge.py C0085 actor.glb --list for material names then scripts/forge.py C0085 actor.glb Coat=1e5589 using the chosen ID and colors. Save the returned hash in continuity records. Palette edits retain geometry.
For new silhouettes use $blender-director or a licensed MakeHuman base if available. Model at meter scale, set pivot at contact, check normals, UV density, texture color spaces, skin bends and facial keys. Export GLB, reopen and verify scale, clips and materials under scene lighting. Keep reusable approved files via sibling samikxcodexmotion/assets/studio/shelf.py keep U-name actor.glb "description" --source "origin and license".


Resolve scripts relative to this skill. Use fresh project output paths and preserve source files.
