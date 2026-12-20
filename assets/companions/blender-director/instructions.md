---
name: blender-director
description: Use Blender and Python for editable 3D models, character rigging, animation, scene lighting and GLB asset handoff to Three.js. Use for Blender setup checks or with samikxcodexmotion for original animated shorts.
---

# Blender Director

Find Blender via BLENDER_EXE, the portable Windows installation at %LOCALAPPDATA%\CodexVideoTools\blender\blender.exe, or PATH. Use the installed bpy API to check version-sensitive operator arguments.

For a setup check run only the command below with the resolved executable in $blender. Verify exit status and the reported version and operator. Skip media generation for setup or skill changes.

```powershell
& $blender --background --factory-startup --disable-autoexec --python-exit-code 1 --python-expr "import bpy; print(bpy.app.version_string, bpy.ops.export_scene.gltf.get_rna_type().identifier, bpy.app.build_options.cycles)"
```

For an asset request, write a project-local Python script and run the same flags with --python followed by the script path in place of --python-expr. Use absolute paths. Preserve existing files by editing a copy. Save a native .blend when an editable scene is requested. Work in metres. Set the timeline and camera to the brief. Use fitted armatures, checked skin weights, contact constraints and facial shape keys for hero characters. Separate rigid hinge and grip pivots. Keep materials compatible with the destination renderer.

For Three.js, export a binary GLB with Y up. Bake constrained motion for export, keep the editable rig in the .blend and check that the target retains joints, morphs, named clips, image maps and scale. Rebuild custom inks and lighting in Three.js. Use GLTFLoader and sample AnimationMixer at absolute shot time. Verify existing deliverables without creating extra demos. Only render when the task calls for it.
