# Cinematic Edition | Default production reference

Use the final **The Price of a Flame – Cinematic Edition** master for style, performance, lighting, camera movement, timing, captions and finish. This is the approved edition. The director’s cut, Winter Cut, Final Blender Cut and isolated Take D are earlier iterations. Zelva remains a secondary diagnostic for realism and movement. The current user brief takes priority.

## Select the right kind of reuse

Run these from the installed skill directory. Use a fresh output directory in the project. The verified MP4, SRT and Blender ZIP live under ~/Documents/Codex/SamikXCodexmotion-References/Cinematic-Edition on the production PC. On another machine use the [bundled portable project](../portable-production.md) automatically. Set SAMIK_CINEMATIC_DIR only for an external original package, required for exact MP4 copies. [Manifest](manifest.json) pins their names and hashes.

- For the same video unchanged, run `python scripts/cinematic.py --exact NEW_FOLDER`. Deliver the verified bit-for-bit MP4 and matching subtitles. No re-encoding.
- For an edit, sequel or new film in this style, run `python scripts/cinematic.py --project NEW_FOLDER`. Start from Flame.blend and its adjacent audio and render scripts. Preserve the master and work in the copy. Use the actual camera track in images.json, not the old example coordinates. Follow READ ME.txt. The flat editing viewport and a standard Blender F12 render omit the custom ink and finishing passes.
- For a new story, preserve the visual language while adapting cast, setting, performance, action and timing. Replace inherited dialogue, animation, sound, captions, moral, metadata and cover where appropriate. Rebuild shot and contact data for the new staging. Never present a copy of the old story as a new film.
- If the package is missing or fails verification, report that exact reuse is unavailable. Use the documented [shot map](shots.csv) for planning and label approximations.

## Direct from the approved master

Verify with `python scripts/cinematic.py` and inspect relevant frames and audio before blocking. Use the included lossless stills and the animated Blender timeline when the original film is unavailable. Use frame-matched video review only with an actual baseline clip. The 34 shots use inclusive Blender frames 1–1560 at 24 fps, portrait 1080 × 1920, 65 seconds with the last five reserved for the moral. Treat these as defaults for this format. Use the duration the user requests.

| Frames | Performance and camera |
|---|---|
| 1–91 | Lead with finger pressure on the copper coin. Establish both actors and the practical light. |
| 92–166 | Start wider on Anya and her candle. Move in with her request. Keep her approved kerchief, bangs, freckles, gold studs and blue coat for returning appearances. |
| 250–305 | Begin low by the candlestick. Lift and shift focus toward Pavel’s face during the demand. Keep his thumb clear of the flame, lips sealed for the P at 270–271 and the grip planted. In this final angle the caption is below the gesture at y=1610. |
| 664–893 | Let the shutter, extinguished wick and smoke drive the cut. Pull away into blue window light while Pavel settles. Preserve readable eyes. |
| 1120–1254 | Start with Pavel’s open hand and follow his question inward. Arc around Anya’s answering gesture. Contrast warm wax and brass against cool shadow. |
| 1305–1440 | Repeat the penny composition, soften the merchant’s expression and give the boy a separate reaction. |
| 1441–1560 | Hold the three flames, gold ornament, ivory serif first line and gold italic answer. Preserve the soft final fade. |

Use dimensional ink contours, differentiated materials, soft background focus, motivated candle bloom, cool fill, restrained snow and expressive eyes. Keep subtitles away from fingers and faces. Use the original mix as a balance reference. For new lines check consonants against the actual speech.

## Accept only after inspection

Run `python scripts/reference_review.py --baseline A.mp4 --candidate B.mp4 --start 249 --first 250 --out NEW_REVIEW` for trimmed 56-frame price takes. Use zero-based source offsets for other shots. Check the action at normal and quarter speed. Use the [secondary checks](../zelva-quality.md) for diagnosis. Require cut continuity, readable silhouettes, no prop drift, expressive hands, speech closures, a motivated camera and a resolved ending. Keep prior approved files if any criterion regresses. A matching file hash proves exact reuse. A new render requires visual and audio review.
