# Eleven Seconds
## Production prompt for Astra

Act as the director, character animator, cinematographer, sound editor and Three.js lead for an original 96-second fictional short. Build the film in an actual 3D scene. Deliver editable source, a seekable vertical preview and a rendered master if rendering is available. If you can only prepare a plan or code, identify what actually ran. Use this document on its own or with the matching JSON and camera module. The supplied camera module animates framing only. You must build the actors, environments, lighting, props, facial performance and sound.

### The one thing the audience should notice

An elderly widower pays for an entire movie to hear eleven seconds of his late wife's voice. A new usher discovers eight more seconds. His change of heart is visible in a seat hinge. Give that hinge the same care as a face.

The opening should make us wonder what is wrong with Tom. Halfway through, it should be obvious why anyone in his place would do exactly the same thing. The last sentence gets two words. No explanatory card, flashback after the ending, logo or moral.

### Delivery clock

Portrait 1080 × 1920, square pixels, 24 fps, exactly 2,304 output frames numbered 0–2303. Frame 2304 is the exclusive end. A 48 kHz track gives exactly 2,000 audio samples per frame. Use scene units of metres, Y up. Compose for a phone from the start. Keep the eyes, clues and text inside x 8–87% and y 8–84%. Let architecture bleed past the frame. Frame zero must already show the ticket under the punch.

Create a fictional, slightly rain-worn neighborhood cinema called the Oriole in the present day. Maintain a consistent spatial map. The repeated visits, the conversation, the archive search, the private preview and the final public screening are separate periods. Condense the wait between them with a matched cut. The recorded greeting at 20–31 seconds plays in real time. Start the stopwatch at full dim on frame 480 and stop at his first seat movement on frame 744. The final screening compresses the same wait by jumping ahead to the end of the greeting.

### Cast to model and rig

**Tom Vale, 68, 1.77 m.** A retired upholsterer. Sloped left shoulder, narrow hips, long oval head with a square jaw underneath, broad knobby fingers, a crescent of white hair above one ear and a short hooked nose. Dark olive raincoat #454C38 over a faded apricot knit #CA805F, tobacco trousers, resoled oxblood shoes. His left cuff has three mismatched threads. He plants his right heel a little more loudly. He folds paper with his right thumb against the left index finger. He hears better on his right. At rest his eyebrows suggest irritation. The smile starts in his left cheek. For grief, let him stop his hands. Save the open mouth and released shoulders for the laugh.

**Mina Das, 26, 1.61 m.** Compact upright posture, blunt black bob tucked on one side, broad cheeks tapering toward a small chin, one high right eyebrow, green enamel stud, wine uniform #692638, faded cream piping, narrow brass name strip. Thin torch in left hand clipped away when she needs both hands. Early on, count with her right thumb tapping the index, middle and ring fingertips while glancing at a wristwatch. Late in the story she stops counting. She looks away when Tom needs privacy. Never animate a knowing wink or have her explain the reveal.

**Nell Vale, seen in a recording session eleven years ago, 58 then.** Fan-shaped brown hair streaked silver, small gap between upper incisors, strong straight brows, green uniform #1C655A and an ivory brooch matching the framed photograph. Talk past the pop filter in profile. On the outtake, shift her eyes from the copy to Tom, straighten one cheek against a smile, inhale and lose the line. Use one original voice performer for both recordings. No impersonation. Younger Tom has the same nose, cuff habit and handedness. Keep his hair darker, shoulders higher, tin less worn.

**Audience.** Model six distinguishable base silhouettes and vary costume, hair, glasses and posture for 22 occupied seats. Front rows need real hands and heads. Offset head turns and jacket settling by 4–19 frames. No repeated idle wave through a row. Keep F5 empty on early visits, occupied by Mina in the final screening.

### Look development

Use original full-bodied, sculpted and skinned people. The projected image should have the strong graphic shapes of hand-inked character animation. Favor the legibility of the brow ridge, nose in profile, folded lids, small cheek marks, grouped hair, individually drawn fabric seams and strong jaw. Give the cast two broad diffuse tones and a small warm highlight, narrow colored contour shadow, fine hatching on select details and no plastic skin sheen. Pick a slightly warmer shadow on a lit cheek than on the coat. Outer ink about 2.3 px at final width, interior details about 1.1 px. Prevent line crawl with supersampling. Test color and silhouette in a three-quarter turn. None of the characters are flat cards.

Give the building and movable objects richer physically based materials. Retain broad light shapes and restrained secondary colors behind the actors. Everything close enough to touch has thickness, a joint, a support and a contact shadow. Use a subtle film grain of about one display code value after grading. Keep text clean. In a still frame, the face should read before the upholstery.

| Item | Physical construction and rendering |
|---|---|
| Ticket | 84 × 42 mm off-white paper with a vermilion band, blue F6, date stamp, pale fibers and a real 5 mm punched aperture with one ragged lip. Keep its curl after folding. |
| Punch | Cast iron shoe, tarnished brass lever at 0.36 roughness, polished thumb patch and spring return. Show the hole only after the pin crosses the paper. |
| Tin | 63 × 43 × 15 mm rounded red enamel tin. Coated face metalness 0, roughness 0.32. Bare edge metalness 0.95, roughness 0.24. Silver crescent on front right. Hinged lid stops at 112°. Two chalky white 11 mm mints. He keeps refilling the old tin. The folded stub fits beneath them. |
| Seats | 0.53 m pitch, 0.91 m between rows, 0.45 m sitting height. Velvet nap changes along the seat center. Hinges show oil at the pin and chipped paint near the floor. Seat rotates 72° up when unloaded. |
| Booth | Wired glass, old masking tape residue, a cork board, labeled grey archival boxes, ABS hub, short braided cable resting under gravity. The computer monitor is the light source for Mina's eyes. No floating interface. |
| Lobby and street | Walnut veneer with aligned grain and brass corners, worn patterned carpet, narrow grout in terrazzo, oxidized screw slots, real steel door stops. Outside, broken reflections follow shallow water and the sidewalk slopes toward the curb. Keep details still unless acted on. |

### Geography and light

For the auditorium set the floor below F6 at (0,0,0). The screen is on +Z at 9 m. The audience looks toward +Z. Cameras facing the seated audience work from +Z toward −Z so +X projects right. F5 sits at x −0.53. Keep the aisle and aisle-end door on screen left at x −1.45 and −2.45. Enter left to right and leave right to left. The high loudspeaker is to Tom's anatomical right, on negative X. Put the projection booth behind the audience. Keep the exit lamp visible on one edge in wides. Mina works the aisle on earlier visits. At the final show, stage a coworker covering her post so she can sit down. A seat may occlude a lower torso, never an essential grip. Mount camera targets on empty stage nodes with world-space transforms. Move obstructing camera positions along a feasible aisle or gap before hiding any geometry.

| State | Source and strength | Timing and visual consequence |
|---|---|---|
| Box and street | Low 4300 K evening sky from upper left, amber 2750 K marquee grazing from behind, cool fill two stops below the key. | The first brass glint crosses the pin on contact. Reflections stretch down the wet pavement. No artificial flare. |
| House before show | Frosted 2900 K sconces on both walls, slightly brighter left, low 6200 K spill through the side door. | Start the dim at frame 446. Rear practicals fall first and front row follows six frames later. Reach the listening level exactly at frame 480. |
| Listening | Exit lamp kisses Tom's right ear. Hold a dim, cool overhead bounce 2.3 stops below the lit lobby. | Keep the screen physically dark for the entire greeting. The projection beam stays off. Hold exposure and preserve eye whites. |
| Archive | Narrow 3350 K desk light high camera right, soft 6500 K screen from below to the left. Shelf side falls about two stops below. | Mina copies only the archive tail to the handheld player after the headphone check. Show the player connected beside the monitor. When the drive mounts, a real LED comes on. The waveform is a texture from the actual recording. No brightness pulse on every word. |
| Memory | Warm bounce from a pale wall, cloudy daylight through wired glass, warm rim only along Nell's hair and mic. | Match the round microphone grille to the photograph reflection, then match the tin between years. Keep the same contrast as the present. |
| Last show | Start the screen spill at frame 2196. Raise a broad 6000 K rectangle over 10 frames to about one stop above the dark listening level. | First see the color on his cheek and wet lower eyelid. Leave the source off camera. Do not wash out his expression. |

Use fixed exposure and a consistent display transform. Place broad sources outside the visible frame, use shadow-casting proxies when needed, and check that hand shadows cross the props correctly. Resolve direct and indirect light once. Bake static bounce if necessary. Use local probes for metal and glass. Keep a slightly soft shadow edge under the chin and a small sharp contact patch at the feet.

### Movement and contact notes

- **F0–35.** Begin with pressure already on the paper. Lever takes up play through frame 6, pin touches at 9, paper gives at 11, chad clears at 13 and spring returns by 20. Thumb slides the ticket only after the pin clears. Use the same sound plus a different room tail for later punches.
- **F36–83.** Knees flex before release. Feet remain planted. Pelvis travels forward between knees and rises. Cushion unloads before the hinge accelerates. Seat returns with 3° overshoot and a small damped check, then stops. On the last visit the spring stays compressed.
- **F300–419.** Walk at 1.15 m/s with about 0.60 m per step. Lead the seat reach with eyes, hips decelerating before the planted turn. Pin the left palm to the rim as the seat lowers. Do not slide the palm through fabric. Land the pelvis, compress the cushion 18 mm, recover 6 mm. Release the hand once weight transfers.
- **F612–671.** Keep the tin on a stable thigh. Index and middle fingers curl under the edge 3 frames apart. The thumb crosses the lid seam. The last movement is a 2 mm squeeze. Hold the object still for the rest of the shot.
- **F1284–1391.** Grip the USB drive at two pads. Resolve palm and individual knuckles, then the cap. Track which hand holds the cap. The plug slides along the socket axis only after alignment. Place the strain-relieved hub under the other hand. No cable penetration.
- **F1728–1907.** Two sweets hit worn metal in the past. Nell's eyes go to young Tom 4 frames before her chin. She starts to laugh on the last word. Cut back to older Tom at 1848 during his name. Her laugh plays over his listening face until 1908. Hold the same camera through the next interval. Let the lower lip, cheek, blink and shoulders respond sequentially.
- **F2088–2303.** The cut into the packed theatre skips the wait. Mina takes one mint. The other remains above the folded ticket. The hinge holds. Screen light comes up. Roll the remaining mint a few centimetres, stopping against the folded edge over the smaller aperture. Match the white disc to the brass pin in the first frame at x 50%, y 46%. Give it eight frames to settle.

### Sound, voice and captions

Use an original close-miked storyteller. The opening is a matter-of-fact puzzle. Slow slightly on the word “lady.” Leave the memories unforced. Nell's public voice projects through a modest band-limited speaker and a short room return. The archive uses the same mic without the hall filter. Hear the old tin before seeing its earlier state. Preserve the eight-second archive tail from frames 1716–1907. Play no narrator over it. In the final screening omit the middle of the announcement through an editorial time jump. Let the last syllable of the familiar PA line arrive quietly under the preceding cut.

Use a sparse original brushed percussion and felt-piano pattern, 80 BPM, 18 frames per beat, only where it helps. Lower it under the listening scenes and remove it from the archive reveal. Keep speech intelligible on a mono phone speaker. Start around −15 LUFS integrated, ≤ −1 dBTP, then listen. The missing seat snap near the end is a sound cue. Do not fill it with a riser.

Use the spoken lines below. FX rows are stage directions. Subtitle just the spoken words in a heavy rounded sans, warm yellow #FFD04B, 4 px dark outline at final size, modest dark offset. Start near 46 px at 1080 wide. Keep one line of 1–4 words around y 0.79 unless it covers the clue. Break at a spoken unit. No animated word bouncing. Cut or fade out over two frames at pauses. Record first, align by actual syllables and test at phone size.

## Voice score

All elapsed times below are in seconds, with the end excluded. The frame numbers in the shot list are authoritative.
| In–out | Voice | Performance |
|---|---|---|
| 0.17–3.33 | Narrator | Every Friday, Tom spent eight dollars at the movies. |
| 3.54–7.88 | Narrator | And every Friday, he walked out before the picture started. |
| 8.12–12.29 | Narrator | Two years. Same ticket window. Same seat. F six. |
| 12.54–17.33 | Narrator | Mina, the new usher, timed him from lights down to seat up. |
| 17.67–19.54 | Narrator | Eleven seconds. |
| 20.50–22.29 | Nell · PA | Good evening, everyone. |
| 22.67–25.42 | Nell · PA | Please switch off your phones, |
| 25.62–28.08 | Nell · PA | unwrap your sweets, |
| 28.33–30.71 | Nell · PA | and enjoy tonight’s picture. |
| 31.21–33.04 | Narrator | That was it. He was gone. |
| 33.58–35.33 | Mina | Don’t you like the films? |
| 35.79–37.75 | Tom | I come for the lady. |
| 38.17–42.96 | Narrator | He pointed to a photograph of Nell, who’d managed the place for thirty years. |
| 43.54–46.33 | Narrator | His wife. She’d died two years earlier. |
| 46.67–50.92 | Narrator | The cinema was closing Friday. They’d already sold the speakers. |
| 51.21–55.79 | Narrator | Mina spent all night going through boxes in the projection booth. |
| 56.08–58.04 | Narrator | She found the original recording. |
| 58.42–60.38 | Narrator | It ran for nineteen seconds. |
| 60.75–63.04 | Narrator | Somebody had cut off the last eight. |
| 63.21–65.25 | Narrator | She listened to them twice. |
| 65.67–70.21 | Narrator | On Friday, before the doors opened, she put those eight seconds in Tom’s hands. |
| 71.50–72.33 | FX | Two mints rattle on the old recording. |
| 72.42–73.83 | Nell · outtake | Oh, for goodness’ sake, |
| 74.04–77.38 | Nell · outtake | I can hear those mints from here, Tom. |
| 77.38–79.50 | FX | Nell breaks into a real laugh. A chair squeaks. The archive ends. |
| 79.50–82.46 | FX | Tom catches his breath, then laughs back. Give him time. |
| 82.79–86.67 | Narrator | He’d heard the announcement a hundred times. He’d forgotten how she laughed. |
| 87.29–89.67 | Narrator | That night, the lights went down. |
| 89.83–91.08 | Narrator | Eleven seconds. |
| 91.75–94.17 | Narrator | Twelve. Tom stayed. |

## Frame-accurate camera and action score

Read each interval as [first, until). The next shot begins exactly at until. The two triples are **vertical span in metres at the target, azimuth in degrees, elevation in degrees**. At zero angles the camera sits on +Z facing the target. A positive azimuth puts it to the target's right. A positive elevation raises it. The FOV is vertical and stays fixed within each shot. These are original camera choices. The move column gives local first and last frames of movement, both included. Hold before and after. A dash means lock the rig.

For each local frame compute u = clamp((local − firstMove)/(lastMove − firstMove), 0, 1), then q = u²(3 − 2u). Interpolate each of the three values by q. Compute distance d = span / (2 tan(verticalFOV / 2)). Convert all angles to radians before trigonometry. The camera offset from the aim is d × (cos(elevation) sin(azimuth), sin(elevation), cos(elevation) cos(azimuth)). Aim the lens at the locator. Keep roll at zero. This defines the speed, position and holds for every frame. The two world tracks below have constant travel between their ends. Avoid adding a second smoothing filter to the output.

A locator is a named composition point, generally fixed during a shot. A face locator is the planned neutral eye position with a little space above it, not a head tracker. Let the character move against it. Place it slightly below the eyes to put them above center. Offset the locator toward the look for lead room. A prop locator sits at its physical plane. For a pair, place the locator between the subjects. For the stage named memory, use the younger cast. Set up separate local axes at each location, preserving screen direction inside it.

- For aisle/track, translate the entire rig in +X by 1.15 m/s with Tom. Its absolute start is the mark he crosses on frame 300. For booth/waveTrack, travel 0.085 m right from local frame 2 to 49, matching the cursor. Stop without drifting.
- For booth/wave, start focused on the reflected eyes. Transfer focus to the waveform during local frames 19–31. Use the reflection's virtual distance, then the physical monitor plane. For the archive insert and return, keep tin coordinates matched across the edit.
- For the face hold at frame 1908, keep the previous neutral locator frozen. This is a continuation, so preserve the pose, camera, room and audio. The camera stays still as the smile opens.
- For short inserts use enough depth of field to keep the interacting fingertips and evidence simultaneously readable. Limit background blur until the essential architecture can still be recognized. Maintain a crisp silhouette after downsampling.
- Do not cut simply because a caption changes. A shot may hold several phrases. Within interval 05 use the two indicated match edits. The plus sign in a direction means local frames from that interval's first frame.

### 01 · 0–1.5 s · frames 0–35

**box/ticket** · 28° vertical · 0.32 / 14 / 44 → 0.17 / 14 / 44 · Hold 0f · move +0 to +28 · hold 7f · peak 0.39 m/s relative to aim

A red-banded ticket for F6 already pokes out of the brass slot. A broad thumb traps it as the punch drops at +11. End on the round hole with a curled lip.

*Sound.* Dry click at +11, street rain below.

### 02 · 1.5–3.5 s · frames 36–83

**house/tomChest** · 42° vertical · 1.22 / -14 / 1 → 2.7 / -14 / 7 · Hold 2f · move +2 to +39 · hold 8f · peak 1.89 m/s relative to aim

Tom rises into the light, coat catching the seat edge. The spring seat flips up after his weight clears. Behind him the audience settles.

*Sound.* Seat clack, then one faint metallic double tick.

### 03 · 3.5–5.5 s · frames 84–131

**aisle/door** · 45° vertical · 3.7 / 9 / 12 → 3.7 / 9 / 12 · Locked relative to locator

He walks left out of the dark auditorium. Mina steps back with the torch. He slips past her before she can speak.

*Sound.* Handle release. Light leaks in.

### 04 · 5.5–8 s · frames 132–191

**house/rowF** · 36° vertical · 3.6 / -8 / 9 → 1.45 / -2 / 3 · Hold 3f · move +3 to +49 · hold 10f · peak 2.63 m/s relative to aim

Travel through two blurred seat backs to the vacant F6. All the other faces brighten as the feature starts. Cut on its brass numeral.

*Sound.* Feature fanfare behind a closed door.

### 05 · 8–10 s · frames 192–239

**box/ticket** · 28° vertical · 0.22 / 14 / 44 → 0.22 / 14 / 44 · Locked relative to locator

Three paid Fridays in one stable composition. Hard match changes at +16 and +32. Different cuff dampness, ticket dates and change. Same hole.

*Sound.* Three spaced clicks. No dissolve.

### 06 · 10–12.5 s · frames 240–299

**box/tomEyes** · 32° vertical · 0.97 / 8 / 0 → 0.58 / 8 / 0 · Hold 5f · move +5 to +48 · hold 11f · peak 0.57 m/s relative to aim

A wet fringe over one temple. Eyes smile before the mouth. Tom nods to the cashier, thumb folding the ticket once below frame.

*Sound.* One small paper crease.

### 07 · 12.5–15 s · frames 300–359

**aisle/track** · 44° vertical · 2.32 / -10 / 2 → 2.32 / -10 / 2 · Hold 0f · move +0 to +59 · hold 0f · 1.15 m/s right

Side track with Tom moving right at 1.15 m/s. Mina and her torch pass near lens. Keep his shoulders at the same height.

*Sound.* Soles change from tile to carpet.

### 08 · 15–17.5 s · frames 360–419

**house/seatPair** · 45° vertical · 2.42 / -12 / 14 → 1.76 / -7 / 8 · Hold 0f · move +0 to +48 · hold 11f · peak 0.65 m/s relative to aim

Tom lowers the seat with his left palm before sitting. He sets a scuffed red tin in his lap with his right. F5 remains empty.

*Sound.* Hinge creak, cloth, two mints touch.

### 09 · 17.5–20 s · frames 420–479

**house/tomEyes** · 31° vertical · 0.72 / 5 / 0 → 0.47 / 5 / 0 · Hold 4f · move +4 to +46 · hold 13f · peak 0.39 m/s relative to aim

He turns his better ear toward the speaker. At +26 two rows of bulbs dim, rear then front. The screen stays dark.

*Sound.* Room tone narrows. Leave air for the PA.

### 10 · 20–22.5 s · frames 480–539

**house/speaker** · 26° vertical · 0.72 / -17 / -14 → 0.47 / -17 / -14 · Hold 0f · move +0 to +49 · hold 10f · peak 0.40 m/s relative to aim

Painted perforations, one missing screw, lint along the lower rim. The speaker sits high beside the unlit screen. Only a thin stripe of aisle light.

*Sound.* PA relay ticks at +0, a soft inhale at +7.

### 11 · 22.5–25.5 s · frames 540–611

**house/tomEyes** · 29° vertical · 0.56 / -8 / 1 → 0.42 / -8 / 1 · Hold 5f · move +5 to +59 · hold 12f · peak 0.18 m/s relative to aim

His gaze stays level. A blink waits until the voice pauses. The warm light on the ear comes from the exit lamp.

*Sound.* Full announcement continues. No score.

### 12 · 25.5–28 s · frames 612–671

**house/tin** · 25° vertical · 0.34 / 18 / 34 → 0.19 / 18 / 30 · Hold 3f · move +3 to +48 · hold 11f · peak 0.27 m/s relative to aim

His thumb is braced over the lid. Two fingertips curl under it to keep it quiet. Trace a worn silver crescent at one corner.

*Sound.* Velvet and a coat button. Suppress the rattle.

### 13 · 28–31 s · frames 672–743

**house/tomEyes** · 28° vertical · 0.39 / 0 / 0 → 0.39 / 0 / 0 · Locked relative to locator

Nell finishes. Tom mouths the last two words in time, almost invisibly. Hold until the relay drops. No feature light yet.

*Sound.* The entire PA interval is exactly 264 frames, ending before frame 744.

### 14 · 31–33 s · frames 744–791

**aisle/minaChest** · 38° vertical · 1.52 / 16 / 1 → 1.04 / 16 / 1 · Hold 0f · move +0 to +36 · hold 11f · peak 0.70 m/s relative to aim

On the cut the seat starts to rise. A shoulder passes close left, uncovering Mina. She looks down at his stub, then follows his coat with her eyes. He is leaving again.

*Sound.* Spring seat rings offscreen.

### 15 · 33–35.5 s · frames 792–851

**foyer/tomMina** · 42° vertical · 2.5 / 3 / 4 → 1.98 / 5 / 4 · Hold 0f · move +0 to +48 · hold 11f · peak 0.51 m/s relative to aim

She catches up in the lobby. Open hand toward the poster. His back foot stops first, shoulders still going.

*Sound.* Fan through the wall, key ring settles.

### 16 · 35.5–38 s · frames 852–911

**foyer/tomEyes** · 34° vertical · 0.82 / -12 / 1 → 0.59 / -12 / 1 · Hold 6f · move +6 to +51 · hold 8f · peak 0.30 m/s relative to aim

Tom looks up toward the booth window before answering. His smile disappears on a breath. Leave headroom for his look.

*Sound.* His first line is conversational, almost embarrassed.

### 17 · 38–40 s · frames 912–959

**foyer/photo** · 26° vertical · 0.56 / 10 / 0 → 0.24 / 10 / 0 · Hold 1f · move +1 to +37 · hold 10f · peak 0.69 m/s relative to aim

His bent finger touches a framed staff photograph. Move in until a younger Nell in a green uniform and a younger Tom fill frame.

*Sound.* One nail on glass.

### 18 · 40–43.5 s · frames 960–1043

**memory/mic** · 37° vertical · 0.26 / 8 / 6 → 1.58 / 22 / 0 · Hold 0f · move +0 to +68 · hold 15f · peak 1.06 m/s relative to aim

Match circular reflection to microphone grille. Pull back to reveal Nell recording. Younger Tom is soft in the doorway, a red corner in his right pocket.

*Sound.* Booth fan, a breath. Leave the pocket unexplained.

### 19 · 43.5–46.5 s · frames 1044–1115

**foyer/tomEyes** · 33° vertical · 0.66 / -12 / 0 → 0.48 / -12 / 0 · Hold 7f · move +7 to +58 · hold 13f · peak 0.21 m/s relative to aim

Back to Tom in exactly the earlier angle. His eyes remain on the picture. Bring Mina into focus behind his ear, head dipping once.

*Sound.* Let one quiet beat follow the line.

### 20 · 46.5–49 s · frames 1116–1175

**front/sign** · 48° vertical · 8.6 / -21 / -7 → 5.6 / -16 / -5 · Hold 0f · move +0 to +51 · hold 8f · peak 2.44 m/s relative to aim

Rain on the marquee. The last letter slides into a rail reading FINAL SHOW FRIDAY. A worker on a step ladder provides scale.

*Sound.* Metal scrape carries across the cut.

### 21 · 49–51 s · frames 1176–1223

**foyer/switch** · 30° vertical · 0.68 / 18 / 21 → 0.31 / 16 / 21 · Hold 0f · move +0 to +37 · hold 10f · peak 0.67 m/s relative to aim

A work glove labels the sound rack for removal. Mina sees an unplugged spare amp being wheeled away. Keep the active unit powered.

*Sound.* Cart wheel with one flat spot.

### 22 · 51–53.5 s · frames 1224–1283

**booth/shelf** · 38° vertical · 1.64 / 21 / 3 → 1.64 / -10 / 3 · Hold 0f · move +0 to +54 · hold 5f · peak 0.86 m/s relative to aim

Sweep along file boxes. Mina pulls the box matching the theatre crest and slides it against her hip. Rest against the shelf before changing grip.

*Sound.* Cardboard drag masks the cut.

### 23 · 53.5–56 s · frames 1284–1343

**booth/drive** · 28° vertical · 0.42 / 8 / 41 → 0.24 / 8 / 41 · Hold 4f · move +4 to +50 · hold 9f · peak 0.28 m/s relative to aim

Mina opens a padded archive case. She lifts an old USB drive by its sides. A faded handwritten label reads HOUSE VOICE. Close on its nicked cap.

*Sound.* Cap snick replaces the punch sound.

### 24 · 56–58 s · frames 1344–1391

**booth/keyboard** · 33° vertical · 0.58 / -12 / 32 → 0.35 / -12 / 25 · Hold 0f · move +0 to +37 · hold 10f · peak 0.39 m/s relative to aim

Connector meets its socket. A drive light pulses after insertion. Her free hand steadies the hub. Frame the connector side-on.

*Sound.* Soft detent, no fabricated computer alarm.

### 25 · 58–60.5 s · frames 1392–1451

**booth/wave** · 26° vertical · 0.45 / 7 / 0 → 0.24 / 7 / 0 · Hold 2f · move +2 to +50 · hold 9f · peak 0.34 m/s relative to aim

Rack from her reflected eyes to the archived waveform. An eleven-second selection ends. A thin tail continues beyond the marker.

*Sound.* A few syllables of the approved take scrub past.

### 26 · 60.5–63 s · frames 1452–1511

**booth/waveTrack** · 28° vertical · 0.18 / 3 / 0 → 0.18 / 3 / 0 · Hold 2f · move +2 to +49 · hold 10f · 0.043 m/s right

Track the cursor right across the thin gap to a second cluster of peaks. Keep the eleven-second marker visible at left until halfway.

*Sound.* A small digital click, then a double rattle on the headphones.

### 27 · 63–65.5 s · frames 1512–1571

**booth/minaEyes** · 29° vertical · 0.55 / -5 / 0 → 0.35 / -5 / 0 · Hold 0f · move +0 to +43 · hold 16f · peak 0.32 m/s relative to aim

Her eyes stop scanning. Right brow lifts. She slips one headphone cup off and looks down through the booth glass. The connected player shows the eight-second clip as the shot ends.

*Sound.* We hear only headphone leakage. Preserve the words for Tom.

### 28 · 65.5–68 s · frames 1572–1631

**house/rowF** · 42° vertical · 4.2 / 1 / 11 → 2.05 / 1 / 6 · Hold 0f · move +0 to +51 · hold 8f · peak 1.99 m/s relative to aim

Last Friday. House still empty. Mina brings Tom in before doors open, moving right. They approach F5 and F6. Ellipse on the seat lowering at the next cut.

*Sound.* Rain has stopped. Let the hall feel larger.

### 29 · 68–70.5 s · frames 1632–1691

**house/seatPair** · 36° vertical · 1.85 / -10 / 5 → 1.57 / -10 / 5 · Hold 3f · move +3 to +48 · hold 11f · peak 0.34 m/s relative to aim

Mina offers the band, left cup first. Tom takes the band with both hands and seats both cups. She cues the final eight seconds on a small player.

*Sound.* A soft seal closes around the listener.

### 30 · 70.5–72 s · frames 1692–1727

**house/tin** · 27° vertical · 0.3 / 12 / 38 → 0.2 / 12 / 38 · Hold 1f · move +1 to +28 · hold 7f · peak 0.28 m/s relative to aim

The red tin rests loose in his lap. His fingers have not moved when two mints rattle on the recording.

*Sound.* At +24 play the old two-note rattle dry and close.

### 31 · 72–74 s · frames 1728–1775

**memory/tin** · 27° vertical · 0.2 / 12 / 38 → 0.68 / 12 / 23 · Hold 0f · move +0 to +40 · hold 7f · peak 0.93 m/s relative to aim

Match cut to younger fingers fumbling the pristine tin. Reveal the old coat. The lid has the same crescent, still shiny.

*Sound.* Nell inhales to speak. Old booth fan returns.

### 32 · 74–77 s · frames 1776–1847

**memory/nellEyes** · 32° vertical · 0.93 / 14 / 0 → 0.54 / 14 / 0 · Hold 6f · move +6 to +55 · hold 16f · peak 0.50 m/s relative to aim

She glances past the mic toward Tom. Chin turns last. Keep the mic on frame left. A laugh interrupts her mock scolding.

*Sound.* Unprocessed outtake. She is talking to one person.

### 33 · 77–79.5 s · frames 1848–1907

**house/tomEyes** · 29° vertical · 0.52 / -4 / 1 → 0.36 / -4 / 1 · Hold 2f · move +2 to +45 · hold 14f · peak 0.26 m/s relative to aim

Cut on his name. He lifts his eyes, lips part, left cheek starts to lift. The headphones stay put. Do not add a tear yet.

*Sound.* Her last word bridges the cut. Let her laugh run across his reaction.

### 34 · 79.5–82.5 s · frames 1908–1979

**house/tomEyes** · 29° vertical · 0.36 / -4 / 1 → 0.36 / -4 / 1 · Locked relative to locator

Continue the same shot without a cut. He tries to suppress a grin and fails. Give his jaw a small sideways release. Shoulders settle late.

*Sound.* Her laugh ends at the transition. Leave his smaller answering laugh exposed.

### 35 · 82.5–85 s · frames 1980–2039

**house/seatPair** · 40° vertical · 1.74 / 10 / 3 → 2.36 / 12 / 4 · Hold 3f · move +3 to +51 · hold 8f · peak 0.64 m/s relative to aim

Mina watches the screen to give him privacy. He lifts the band and offers it back. Both wait before letting go.

*Sound.* End the archive room tone. No narration over the laugh.

### 36 · 85–87 s · frames 2040–2087

**foyer/door** · 40° vertical · 2.4 / 8 / 4 → 2.4 / 8 / 4 · Locked relative to locator

Latch retracts. A crowd crosses left to right. Wipe with one dark coat to return to the now full theatre.

*Sound.* Lobby chatter becomes a murmur.

### 37 · 87–89 s · frames 2088–2135

**house/seatPair** · 36° vertical · 1.79 / -8 / 4 → 1.52 / -8 / 4 · Hold 2f · move +2 to +38 · hold 9f · peak 0.42 m/s relative to aim

Match the old sitting position. Now a folded stub lines the open tin. He offers Mina one. She takes a mint and leaves the lid open.

*Sound.* One little ping. A faint echo of the regular closing phrase.

### 38 · 89–91.5 s · frames 2136–2195

**house/seatHinge** · 29° vertical · 0.54 / 18 / 3 → 0.54 / 18 / 3 · Locked relative to locator

The neighboring seats shift. Wait on the spring under F6. It remains compressed. Hold the carpet dark until the cut.

*Sound.* Repeat the opening cue without the seat snap.

### 39 · 91.5–94 s · frames 2196–2255

**house/tomEyes** · 34° vertical · 0.65 / 0 / 0 → 0.9 / 0 / 0 · Hold 9f · move +9 to +53 · hold 6f · peak 0.33 m/s relative to aim

Blue screen light reaches his eyes. He is still sitting there. Keep the empty air above his hair steady as he leans back.

*Sound.* Let the first chord come from the screen.

### 40 · 94–96 s · frames 2256–2303

**house/tin** · 27° vertical · 0.32 / 14 / 44 → 0.17 / 14 / 44 · Hold 0f · move +0 to +39 · hold 8f · peak 0.29 m/s relative to aim

Tom tips the open tin slightly. One mint rolls until it catches on the torn lip of the punched ticket inside. Match the opening shape and position.

*Sound.* One tick at +39. Hold the last eight frames. Loop to the punch.

## Three.js execution contract

Deliver a runnable project with a pinned Three.js version, an entry HTML file, scene modules, rigged characters, environment assets, the timeline, voice stems, audio mix, captions, a preview controller, export instructions and an asset attribution list. Keep dependencies local where practical. Use originals or properly licensed inputs. Do not ship any frames, models, sounds, branding or identifiable people from the reference films. Mark temporary assets as temporary. With no access to a required final asset, name the precise gap and produce the strongest honest partial result.

Use PerspectiveCamera, skinned glTF rigs, named contact sockets, facial morphs, masked animation layers and a deterministic fixed clock. Implement cloth follow-through through secondary bones or cached simulation. For scenery use MeshStandardMaterial or MeshPhysicalMaterial with real scale and color management. Use a dedicated character shader or a tested toon ramp, a stable ink pass, then depth of field, restrained motion blur and display conversion. Draw captions after the lens effects. Keep normal and roughness textures linear. Set color textures to sRGB. Do not apply a second output transform. Reset history buffers on real cuts, including the editorial matches within interval 05. Do not reset on the continuation at 1908.

When the companion files are available, use references/eleven-seconds.json and scripts/camera.mjs. The JSON is plain data. The helper has no dependency on a specific asset loader. Implement the locator resolver in your project. The pseudocode below names the required integration points.

~~~js
import { checkScore, driveCamera } from './scripts/camera.mjs'
const score = checkScore(await (await fetch('./references/eleven-seconds.json')).json())

function renderFrame(f) {
  const t = f / score.fps
  const shot = score.shots.find(s => f >= s.first && f < s.until)
  activateSet(shot.anchor.split('/')[0], f)
  evaluateStoryAndRigAt(t, shot)
  solveHandAndFootContactsAt(t)
  scene.updateMatrixWorld(true)
  const state = driveCamera(camera, score, f, resolveWorldLocator)
  // resolveWorldLocator(name, frame, shot) returns {x,y,z,yawDeg?,focus?:{x,y,z}}
  evaluateLightingAndLensAt(t, state.focusM, shot)
  renderColorInkAndLens()
  drawTimedCaptions(f)
}
~~~

Make the preview seekable by integer frame, with play, pause, frame step, a caption toggle and a time display outside the export. Export only frames 0000–2303, with audio starting at sample zero. Rendering frame 1848 after frame 1908 must give the same result as playing forward to it. Do not derive timing from network loads, the preview refresh rate or unseeded randomness. For motion blur, sample within the active shot. Respect the cut boundary, changing the sampling window near a cut. Start at a 144° shutter equivalent. Use 90° for the ticket and the USB contact. Render the fastest motion at subframes and keep text sharp.

### Review before delivery

1. Compare neutral full-body poses against actor turnarounds, then inspect frames 11, 68, 405, 650, 1320, 1370, 1716, 1848, 1907, 1908, 2196 and 2295. Check hands, ownership, hinge load, reflections, skin shadow, pressure, lid clearance, focus plane and contact shadows. Look at all cuts in motion. Compare frame 2303 with frame 0 side by side.
2. Mute the film. A new viewer should be able to point out the repeated departure, the recording, the private listening session and the final occupied seat. If the theater's geography is confusing, fix the wide before adding another close-up.
3. Listen with the picture hidden. Confirm both mint rattles are distinct, the PA lasts eleven seconds, the separate archive tail lasts eight, the audience hears the laugh, and the narrator never explains the answer over Nell.
4. Watch at 360 × 640. Pause where a caption or player control touches the tin, hinge, face or waveform. Move the text first. Check the full-resolution master for outline shimmer, shadow acne, eye drift, duplicated poses, depth halos and frame drops.
5. Return the actual tested artifacts and a short report of any unresolved issues. Treat this score as the directing plan, never as evidence that frames were rendered.
