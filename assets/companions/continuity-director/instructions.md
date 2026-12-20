---
name: continuity-director
description: "Track visible character, wardrobe, environment and prop state across cuts and detect timeline errors."
---
# continuity-director


Write UTF-8 JSON relative to the asset folder. Run Python scripts/continuity.py shots.json before rendering and after edits.
{"shots":[{"id":"s1","first":0,"until":24,"subjects":{"tom":{"asset":"C0085","file":"actor.glb","wardrobe":"blue"}}}]}
Use contiguous zero-based ranges with exclusive ends. Repeat full stable state for visible IDs including returning subjects. Record motivated differences on the new shot e.g. "changes":{"tom.wardrobe":"changed after rain"}. File content changes require tom.sha256 justification. Resolve exit 1 discrepancies against the story. Compare outgoing and incoming frames for gaze, screen direction and light manually.


Resolve scripts relative to this skill. Use fresh project output paths and preserve source files.
