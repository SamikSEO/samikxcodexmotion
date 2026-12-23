# Location library

Select geography before producing reference sheets. Run scripts/scene_direction.py on the location and mood cues from each shot. Read physical_set alongside the Lemo candidates. Its layout, detail and sound are staging suggestions. Keep the approved floor plan, era, time and reference art ahead of keyword matching. If physical_set is null or the place does not fit, build a custom set. Use --place and --look to resolve ambiguous prompts. Carry the same choices into the Flow prompts and the Blender shot.

    python scripts/scene_direction.py "watchmaker regrets a decision at dawn" --place watchshop --look sunrise
    blender -b --disable-autoexec BLOCKED.blend --python-exit-code 1 -P scripts/stage_library.py -- watchshop sunrise NEW_STAGE.blend

For an environment-only working file, start from an empty Blender scene without a default cube. Keep the current camera when appending to a project. The generated collection stores place, look, layout, detail and sound metadata. The sound note describes a cue to design later. No audio is created.

## Built on demand

The eight procedural locations are constructed locally in metres without downloaded textures or external models. The default camera approach is from negative Y, looking toward positive Y. Stage near the origin with Z up. Keep the central acting space clear. Start the key light near face height using the focus argument described in performance-tools.md. Inspect with the actual actor, hero lens and blocking before approval.

| Identifier | Geography and prop | Suggested beat |
| --- | --- | --- |
| watchshop | Clock wall, left window, workbench at 0.94 m, parts drawers and loose gears | Push from a stopped hand to the watchmaker's eyes. |
| bakery | Brick oven on the right, bread rack left and preparation table | Hold on the rolling pin while the baker makes a decision. |
| library | Central window between bookcases, open book and reading lamp | Cut across the page edge to the listener. |
| station | Covered bench, clock and platform edge with tracks beyond | Keep both actors on the platform. Reveal the clock above the empty seat. |
| greenhouse | Central aisle, planted side tables, roof ribs and glazed walls | Let a leaf enter the foreground before revealing the seedling. |
| harbor | Pier, rope rail, moored boat and distant headland | Rack focus from the rope coil to the sail. |
| market | Striped awning, five slatted produce crates | Track the hand toward the contrasting apple. |
| observatory | Open gallery, telescope and orbital model | Follow a finger along an orbit and tilt to the telescope. |

## Existing modeled locations

Use flat, classroom, cafe or street to append the existing library geometry. Confirm their individual origins and camera approaches before blocking. All twelve sites accept sunrise, day, rain and night. These are four lighting presets, not four independent geometries. Add weather, sky plates, exterior detail and hero surface texture to suit the shot. Repeated geometry can share mesh data. Make a single-user copy before editing only one instance.

Native Blender uses procedural material nodes and area lights. The CPU ink pass uses its own lighting, flat material tags and transparent-pane omission. Transfer practical positions, tune the background and grade to the approved reference, and inspect reflections and silhouettes. Neither an automatic location match nor a structural check is final art approval. During maintenance scripts/check_sets.py checks all combinations in Blender memory without rendering.
