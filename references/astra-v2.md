# Eleven Seconds · Astra production prompt

Direct and implement the original fictional short *Eleven Seconds*. Deliver a 62-second, 1080 × 1920 portrait film at 24 fps, exactly 1,488 frames, with a stereo mix, an editable Three.js scene and a seekable offline preview. Frame zero is the first displayed frame. Preserve the cut order and the rhythm of the script below. The film should make sense quietly on a phone. Keep the reference studio’s logos, footage, characters, dialogue and music out of the piece.

## Performance and art direction

Tom pays full price every Friday to hear his late wife’s cinema announcement. Mina first thinks she is timing a strange customer. On the last night, she finds the discarded tail of the original recording. A peppermint tin turns a public announcement into a private joke. End with the seat staying down. Resist a final explanation.

Give Tom broad angular cheeks, a nearly bald crown, two unruly pale tufts, irregular eyebrows and a white moustache. Dress him in a worn moss jacket over a burnt-orange ribbed collar. His center of mass moves forward before he rises. His eyes seek the speaker before his face moves. At the end the jaw softens, lower lids tighten and one small catchlight gathers under the eye. Keep his expression restrained.

Mina has a dark bob, round wire glasses, three gold pins, a crimson uniform and a brass badge. In the aisle, she tracks Tom before looking down. In the booth, scan left to right, stop on the unexplained waveform, then lift her eyes. Nell has swept plum-brown hair, gold hoops, a cream blouse and teal jacket. She knows the announcement by heart. Let the formal voice relax when she turns away from the microphone. Stage her second turn in the opposite direction to the rehearsed delivery.

Sculpt the heads in volume with ink marks attached to the surface. Use broad stepped shadows on fabric, irregular fine lines at eyelids, crease folds, hair and stubble, dark outlines and narrow warm accents. Avoid sticker-like floating features. Cloth must follow posture. Give supporting patrons smaller silhouettes, lower contrast and offset reactions. Inspect each face in a three-quarter view and in a dark frame.

## Geography, exposure and focus

Use the Oriole, a worn Art Deco theater. Facing the seated audience, put Tom at the origin in F6 with the screen toward positive Z. The next row is 2.44 set units behind and 0.544 higher, staggered 0.855 horizontally. Place the projector 10.3 units behind and 3.34 higher. Keep a continuous visual axis across the aisle, rows and listening close-ups. Insert shots have their own local coordinates and scale. Use the supplied poses in those coordinates. When staging from scratch, rebuild to one consistent real-world scale.

Build actual velvet cushions, rounded brass corners, a spring-hinged seat, worn wood, wet pavement, a ticket press, a small red hinged tin with two cream sweets, a grille microphone and a warm archival portrait. Carry the red accents from the ticket to the tin and the last-night sign. Seat seams, fingerprints, scratches and finish variation should resolve in close-up. Use controlled material reflections, surface relief, contact darkening and localized practical glow. Reserve the highest local contrast for the clue.

Use warm house practicals around 3000 K and cool reflected screen light around 6800 K as artistic starting points. Place a warm key high to camera right, a cool fill from the left, a thin amber rear edge and a small pool over the brass fittings. At 7.57–8.09 s and 13.56–14.43 s lower the house key as the cool fill takes over. Keep eyes readable. Let the projector return at 56.46–56.99 s. Use a cold monitor below Mina’s eyeline in the booth, tungsten strips behind Nell and warm spill on the wet street. Lock exposure during each reveal. Preserve warm and cool separation without clipping highlights.

Frame to the 9:16 aperture using vertical field of view. Move through actual depth. Keep foreground gestures sharper than spectators and soften the distance using a depth buffer. For the handoff beginning at 11.81 s, slide past Tom’s near shoulder and move focus from his eyes to Mina’s between 12.76 and 13.57 s. Slow down as her glasses come into focus. Use short shutter sampling during rapid movement, keep captions outside temporal passes and reset sampling on the cut. Hold on contacts. The companion camera-takes.json stores position, target, orientation, field of view, focus distance and blur strength for every frame of this production.

## Sound and captions

Use an intimate male narrator. Nell’s first pass has narrow speaker bandwidth, a faint hiss and theater reflections. Her second pass is closer and more conversational. Bring the same two high mint clicks back at 43.07 and 43.19 s. Drop the music underneath the recovered words. Delay the piano return until the listener’s face. Let the expected seat clack go missing at twelve. Use gold, sentence-case caption groups of one to four words with a dark stroke. Keep them near 79% height, moving them away from the ticket and portrait text. Leave silent listening beats uncaptioned.


## Voice track

| Seconds | Voice | Text |
|---|---|---|
| 0.14–3.18 | Narrator | Every Friday, Tom paid eight dollars for a movie |
| 3.43–4.46 | Narrator | he never saw. |
| 4.91–6.80 | Narrator | Mina, the new usher, timed him. |
| 7.48–8.99 | Narrator | From lights down to seat up. |
| 9.93–11.02 | Narrator | Eleven seconds. |
| 11.84–13.90 | Narrator | One night, she sat right behind him. |
| 15.00–16.60 | Nell on PA | Good evening, everyone. |
| 17.58–19.38 | Nell on PA | Please switch off your phones, |
| 20.10–21.58 | Nell on PA | unwrap your sweets, |
| 22.62–24.51 | Nell on PA | and enjoy tonight’s picture. |
| 25.90–26.80 | Narrator | That was Nell. |
| 27.30–28.25 | Narrator | Tom’s wife. |
| 28.85–30.56 | Narrator | She’d been gone for two years. |
| 31.12–33.30 | Narrator | The night before the cinema closed for good, |
| 33.98–36.13 | Narrator | Mina found the original recording. |
| 36.62–38.27 | Narrator | It was nineteen seconds long. |
| 39.33–41.74 | Narrator | She played Tom the eight seconds they’d cut out. |
| 44.22–45.23 | Nell off script | Oh, Tom! |
| 45.89–47.85 | Nell off script | I can hear those mints from here! |
| 51.23–53.32 | Narrator | That night, eleven seconds went by. |
| 55.10–55.86 | Narrator | Twelve. |
| 56.66–57.84 | Narrator | The movie started. |
| 59.09–60.32 | Narrator | And Tom stayed. |

## Cut list

Use the first frame in each range and cut before the second. Positions are XYZ start and finish in the shot’s own set. VFOV is vertical degrees. Focus is in the same local units. Use the companion per-frame poses for exact paths when available. Otherwise ease into the stops, using the action to control speed.

### 01 · Friday · [0, 41)

Feed a cream ticket past two used stubs. Stamp at f16, retract the punch, accelerate into the perforation. Keep F6 and the price clear. Warm oak bounce.

Camera (0.17, -0.82, 1.96) → (0.27, -0.36, 0.23). Aim (0.01, -0.14, 0.05) → (0.27, -0.42, 0.05). VFOV 49°. Focus 2.03 → 0.18.

### 02 · The regular · [41, 118)

Cut from the punched circle to the pool of light above the audience. Rush down the seating axis, decelerate on the man in green. His eyes move before his head.

Camera (-0.74, 1.23, 9.18) → (0.15, 0.03, 2.09). Aim (0.00, 0.03, 0.00) → (0.00, -0.02, 0.00). VFOV 38°. Focus 9.07 → 1.88.

### 03 · Witness · [118, 156)

Track right along the aisle as Mina looks left, then down at her watch. Her gold pins, name badge and red jacket distinguish her from Nell.

Camera (-5.93, 1.13, 0.58) → (-5.12, 1.57, -0.28). Aim (-5.42, 1.25, -2.44) → (-5.42, 1.42, -2.44). VFOV 38°. Focus 2.87 → 1.92.

### 04 · Start · [156, 179)

Fill the vertical frame with brass and red leather. Read zero. Let the watch click before the light changes.

Camera (-0.30, -0.48, 1.92) → (0.13, -0.11, 1.37). Aim (0.00, -0.02, 0.04) → (0.00, -0.02, 0.04). VFOV 46°. Focus 1.96 → 1.33.

### 05 · Routine · [179, 216)

House lights drop over half a second. Tom folds at the waist and raises his hips, leaving the camera behind.

Camera (0.85, -0.37, 3.42) → (0.28, -0.37, 2.77). Aim (0.00, -0.21, 0.00) → (0.00, 0.66, 0.00). VFOV 36°. Focus 3.53 → 2.97.

### 06 · Spring · [216, 225)

Cut on the rising coat. The unloaded seat flips up, decelerates against its stop and rebounds. Match the low clack at 9.25 s.

Camera (-0.41, 0.71, 3.87) → (-0.41, 0.71, 3.87). Aim (0.00, -0.93, -0.16) → (0.00, -0.93, -0.16). VFOV 42°. Focus 4.37 → 4.37.

### 07 · Result · [225, 233)

Flash eleven on the same dial. Keep the number above the caption area.

Camera (0.18, -0.06, 1.30) → (0.18, -0.06, 1.30). Aim (0.00, -0.02, 0.04) → (0.00, -0.02, 0.04). VFOV 46°. Focus 1.27 → 1.27.

### 08 · Exit · [233, 284)

Follow Tom from behind as he crosses the bright doorway. Lock each planted foot in the aisle. Let the returning door finish his action.

Camera (0.73, -0.50, 8.30) → (-0.21, 0.23, 6.81). Aim (0.00, 0.81, 0.00) → (0.00, 0.81, 0.00). VFOV 57°. Focus 8.44 → 6.84.

### 09 · Another night · [284, 348)

Start on Tom, reveal Mina standing behind him. She lowers herself into the next row. Travel past his near shoulder and pull focus to her glasses. House lights drop.

Camera (-0.68, 0.03, 4.28) → (1.35, 0.79, 1.69). Aim (0.25, 0.12, -0.42) → (0.83, 0.46, -2.36). VFOV 38°. Focus 4.10 → 3.91.

### 10 · The announcement · [348, 408)

Cut on Mina’s listening pose. Climb toward the speaker, illuminate the pilot and let the grille hide the moving cone.

Camera (-1.58, -1.13, 3.36) → (-0.70, -0.41, 2.33). Aim (0.00, 0.05, 0.09) → (0.00, 0.05, 0.09). VFOV 43°. Focus 3.82 → 2.39.

### 11 · Listening · [408, 479)

Tom tracks the sound, raises his eyes, turns his head and holds. Cool screen fill against a warm hair rim. Stay close enough to see the pupils.

Camera (-1.12, 0.08, 2.89) → (-0.43, 0.08, 1.62). Aim (-0.06, -0.15, 0.07) → (-0.06, -0.03, 0.07). VFOV 38°. Focus 3.02 → 1.60.

### 12 · Plant · [479, 534)

The tin tilts in Tom’s hand. Two sweets roll together. The index arrives on the moving lid, the thumb opposes it. Catch and rebound at 21.60 s.

Camera (0.17, -0.79, 1.59) → (-0.06, -0.34, 1.29). Aim (0.00, 0.16, 0.00) → (0.00, -0.01, 0.00). VFOV 52°. Focus 1.86 → 1.33.

### 13 · The voice · [534, 648)

Carry the announcement through the cut to the warm recording booth. Arc around the microphone. Give Nell a final eye shift after the last word.

Camera (-1.02, -0.13, 2.84) → (0.27, 0.06, 1.91). Aim (-0.09, -0.18, 0.04) → (0.00, -0.08, 0.04). VFOV 39°. Focus 2.95 → 1.89.

### 14 · Relationship · [648, 748)

Match Nell’s face to the photograph. Pull back until the two names and frame are legible. Allow the audience to read in the gap after the line.

Camera (-0.27, 0.60, 2.76) → (0.48, -0.23, 4.33). Aim (0.11, 0.09, 0.00) → (-0.01, 0.00, 0.00). VFOV 46°. Focus 2.83 → 4.36.

### 15 · Deadline · [748, 812)

Rain, reflected marquee and open doors. Push up to FINAL NIGHT. Bright wet exterior for a time jump.

Camera (-1.64, 1.17, 14.27) → (0.33, 1.51, 10.12). Aim (0.00, 3.17, 1.00) → (0.00, 4.30, 1.00). VFOV 59°. Focus 13.52 → 9.55.

### 16 · Discovery · [812, 874)

Mina scans the monitor. Let the blue light replace the red auditorium glow. A slight lift of her eyes motivates the next insert.

Camera (-0.68, -0.21, 3.00) → (0.12, 0.10, 2.09). Aim (0.00, -0.14, 0.00) → (0.00, -0.14, 0.00). VFOV 37°. Focus 2.81 → 1.81.

### 17 · Proof · [874, 959)

Start with the full archive. Slide in toward the gold eight-second tail, keeping the nineteen-second duration and edit point legible.

Camera (-1.15, 0.37, 4.69) → (0.76, -0.14, 2.41). Aim (0.01, 0.01, 0.00) → (0.67, -0.07, 0.00). VFOV 49°. Focus 4.84 → 2.41.

### 18 · Playback · [959, 1025)

Switch to Tom in headphones. His eyes wait for the sound. Keep the keyboard click, then leave space around the recording.

Camera (-1.15, -0.21, 3.33) → (-0.37, 0.10, 2.32). Aim (0.00, -0.14, 0.08) → (0.00, -0.04, 0.08). VFOV 39°. Focus 3.29 → 2.09.

### 19 · Sound bridge · [1025, 1061)

Recreate the old mint noise with the same red tin. Tighten the movement and return to the brass lid edge before the voice.

Camera (-0.40, -0.56, 1.18) → (0.23, -0.32, 1.42). Aim (0.00, 0.07, 0.10) → (0.00, -0.00, 0.10). VFOV 53°. Focus 1.31 → 1.38.

### 20 · Unscripted · [1061, 1158)

Nell hears the rattle, turns away from the microphone and addresses Tom. Lift her chin on his name, dip on mints, smile through the final consonant.

Camera (1.19, 0.13, 2.71) → (0.35, -0.12, 1.86). Aim (0.04, -0.13, 0.09) → (0.04, -0.06, 0.09). VFOV 38°. Focus 2.71 → 1.65.

### 21 · Recognition · [1158, 1228)

Hold on the listener for three seconds. His eyes drop, glass over, then lift. Reintroduce piano here. Avoid explanatory narration.

Camera (0.65, -0.20, 2.12) → (-0.06, 0.10, 1.73). Aim (0.00, -0.14, 0.08) → (0.00, -0.04, 0.08). VFOV 39°. Focus 1.98 → 1.48.

### 22 · Back in F6 · [1228, 1277)

Pull back on Tom still seated, with his hands resting. Mina can see him from the next row. Establish the seat before cutting away.

Camera (-1.15, 0.02, 4.16) → (-0.23, 0.52, 6.08). Aim (0.00, -0.36, 0.00) → (0.00, -0.36, 0.00). VFOV 43°. Focus 4.33 → 6.15.

### 23 · One second more · [1277, 1355)

Show eleven. Let the clock pass to twelve at f1320. The expected hinge sound never comes.

Camera (-0.34, -0.52, 1.97) → (0.18, -0.06, 1.30). Aim (0.00, -0.02, 0.04) → (0.00, -0.02, 0.04). VFOV 46°. Focus 2.02 → 1.27.

### 24 · Stay · [1355, 1488)

The projector engages. Start wide enough to show Tom still sitting. Move through the pool of blue light into a small smile, hold and fade from 60.91 s.

Camera (-0.61, 1.69, 9.39) → (0.24, 0.04, 1.79). Aim (-0.06, -0.23, 0.06) → (0.00, -0.07, 0.06). VFOV 38°. Focus 9.34 → 1.59.

## Delivery check

Inspect the seated wide, the index at the instant of the lid click and the headphone reaction at final size. Check every cut from two frames before through two frames after. Confirm that the twelve on the dial lands with the spoken word, the caption never hides the evidence, the chair remains down in the final wide and the score fades cleanly. Verify frame count, duration, audio sync and playback from a fresh local session. Report what was actually rendered and any approximations.
