---
name: facial-director
description: "Animate dialogue, expressions, blinks and gaze using Rhubarb and optional facial tracking."
---
# facial-director

Run scripts/capture.py input.mp4 track.json with the MediaPipe capture environment Python on upright constant-rate single-performer footage. Inspect missing indices. Interpolate short gaps only, hand-key longer gaps or failed tracks. Sample frames by time at recorded fps.
Run Python scripts/speech.py dialogue.wav mouth.json 24 using actual project fps in place of 24. Use isolated English speech or append --phonetic for other languages. Offset by the line start. Map frame weights to existing morphTargetDictionary entries or Blender shape keys. Clamp weights to 0..1. Give speech ownership of jaw and lips during lines, tracking ownership of brows and eyelids. Key gaze before the head turn. Check closures on M/B/P and return to rest after speech. For absent shapes build keys or animate the jaw bone and disclose limited articulation.


Resolve scripts relative to this skill. Use fresh project output paths and preserve source files.
