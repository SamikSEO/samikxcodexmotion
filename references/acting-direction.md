# Direct a Portrait performance

For new Studio character shots, create a small beat sheet per shot from the script and blocking. Apply it with direct_acting.py after body blocking and before performance.py, hair dynamics, contact correction and Studio review. It works with the twenty Portrait actors. Use an equivalent manually directed pass for other rigs or approved capture. Never overwrite an approved performance. Do not run on setup, status requests or prompts alone.

## Decide what the actor knows

Identify what the actor expected, what changes their understanding and which physical action gives that away. Assign the moment of discovery to the eyes before turning the head. Avoid synchronizing two performers. For a conversation, mark the word or gesture that changes the listener's intention. Let the listener glance, suppress a response or change posture during the other actor's line. Do not wait mechanically for the end of the line. Use the cast habit in assets/acting/portraits/index.json to choose an action.

For Mae, the customer first seems familiar. She notices the key, recognizes the scratch on it, then chooses to return it. Time the glances to the customer, the mark and the customer's hand. Do not change the expression on every word. Choose a blink at an attention shift, not across the reveal.

## Natural facial acting

New Portrait scores default to natural. Preserve existing approved animation. To reproduce older beat sheets set "acting_style": "legacy" on that performer. Never layer a new score over finished capture.

- Start with the thought that changes. Surprise peaks and eases toward a smaller held reaction. Relief and joy soften more slowly. Brow, cheeks, lids and mouth corners release at different strengths. For a sustained change in intention direct a new beat.
- Omit blinks to allow a blink on a major shift of attention or emotional release. The automatic pass avoids surprise beats. An explicit list replaces the automatic choices, including an empty list to protect an uninterrupted stare. Use deliberate timing for shot boundaries and partner reactions.
- Use accents sparingly for a stressed word or a listener registering its meaning. Mark the frame of the stress. Brows anticipate it and the lids respond just after. Choose these marks from the recording. The seven mouth controls remain owned by the voice cues.
- A glance shifts only the eyes, then returns to the main target. Choose a visible reason such as a hand concealing a key. Supply a two-axis delta within ±0.6 and hold in seconds from 0.05 to 0.8. Use ordered, nonoverlapping glances entirely inside the shot. Review alignment through the camera. A long change of focus belongs in a beat.

Optional fields inside one performer for a 72-frame shot at 24 fps

~~~json
{
  "acting_style": "natural",
  "accents": [38],
  "glances": [{"frame": 8, "delta": [-0.22, 0.12], "hold": 0.16}]
}
~~~

A reviewer should be able to identify what the actor noticed before hearing the line. Check that eye focus returns to the partner, the face settles without freezing, the blink leaves the reveal visible and the smile does not snap into speech. Adjust the blocking and repeat the take if needed. Run a fresh Studio preflight after changing the score.

## Shot data

Save UTF-8 acting.json beside optional voice cue files. The example below is silent. Add each actor to performers with their own profile and timing. Names are case-sensitive. Use the exact imported collection name in collection if Blender renamed it.

~~~json
{
  "performers": [{
    "actor": "Mae",
    "first": 1,
    "last": 72,
    "protect": [[15,34]],
    "blinks": [13,51],
    "beats": [
      {"frame":1, "intent":"listen", "look":[0.3,0.05]},
      {"frame":8, "intent":"search", "look":[-0.4,-0.65]},
      {"frame":19, "intent":"surprise", "strength":0.63, "look":[-0.4,-0.65]},
      {"frame":32, "intent":"resolve", "look":[0.53,0.15]},
      {"frame":49, "intent":"relief", "strength":0.72, "look":[0.4,-0.18]}
    ]
  }]
}
~~~

- Use one Blender scene per shot. first and last must match its inclusive frame range at 24 fps or higher. Assemble directed shots in the final camera timeline before the existing release gate. Match outgoing and incoming poses across cuts.
- Each look is a normalized offset in the actor's rest head axes, positive X toward the actor's left, positive Y upward. Stay within [-1,1]. These are directions, not a world-space target solver. Verify eyelines through the final camera. Use listen, search, doubt, surprise, hurt, regret, resolve, relief, joy or neutral. Strength scales expression and posture from zero to one. Blink frames specify full closure.
- Set protect for every existing grip, brace and partner contact including shoulder-sensitive motion. The tool eases torso contributions away before each interval and verifies wrist transforms against the blocked take. Use preserve_torso true throughout a locked capture. It leaves pelvis, legs, wrists and finger keys alone. Establish footing, reaches and opposing thumb contact in the blocking pass. Wrist preservation does not establish actual surface contact.
- For dialogue, add "speech": "Mae.json" and "speech_first": 6 to the performer. Use real Rhubarb mouthCues or the companion's cues, in seconds relative to one isolated voice stem. Align the stem start to speech_first. Use one continuous stem per performer with X pauses. Short A closures take priority. Check every audible M/B/P, tongue and teeth intersection, vowel and return to rest manually. Do not infer spoken lines from silent acting or overwrite approved facial capture.

## Apply and review

    blender -b --disable-autoexec BLOCKED.blend --python-exit-code 1 -P scripts/direct_acting.py -- acting.json NEW_ACTED.blend

Work from a clean, independently appended Portrait collection with quaternion animation and unconstrained head, neck and upper-body bones. The tool samples blocked rotations first, layers head, neck, shoulder and upper-spine motion, and replaces the directed facial and painted eye channels across the shot. It stores the beat settings on each rig. Always revise the original blocking and write a fresh output. Run the separate facial corrective, grip and secondary motion passes on that output. No command here renders footage.

Review the eyes at fast reversals, lids during closure, speech in context, spline continuity and the hands at approach, hold and release. Vary the performance when a preset fights the intention. Require the Studio gate and artistic review before delivery. For maintenance only, scripts/check_acting.py checks all twenty rigs in Blender memory with synthetic cue timing. It is not a perceptual test.

## Recorded dialogue validation

For an actual Studio film, use the approved isolated voice WAV after timing edits and before music or effects. Leave room for rest at line boundaries. Keep a single continuous stem per speaker per shot when possible. If a line crosses a cut, prepare shot-specific stems and check continuity through the cut. Include each WAV in the top-level dependencies array. Set audio to true. A narrator who is never on camera does not require a face track. Declare every visible speaker even during overlapping speech.

Add these fields to the relevant actor entry in the Studio job, keeping its existing rig, face and control names.

~~~json
{
  "acting": true,
  "speaking": true,
  "dialogue": [
    {"first": 6, "wav": "voice/Mae.wav", "recognizer": "pocketSphinx"}
  ]
}
~~~

Use one-based film frame numbers for first, including any silence in the WAV. Use the corresponding shot-local speech_first for direct_acting.py. Keep entries ordered and non-overlapping per face. Use pocketSphinx for English or phonetic for other languages. Point RHUBARB_EXE at a trusted local Rhubarb installation if it is outside PATH or the bundled Windows tool location. FFmpeg and NumPy are required. Never upload a voice or commit recordings to the skill repository.

The existing studio_gate.py preflight, inspect and release commands run the checks automatically. Preflight regenerates Rhubarb cues from each pinned WAV, samples the Blender controls at every frame and rejects muted, missing or empty shapes. Portrait uses jawOpen, purse, stretch, press, lipBite, upperLip and lowerLip. Map a custom jaw through the actor jaw field. Other unsupported rigs need an equivalent validated control mapping before delivery. Keep approved facial capture intact while resolving discrepancies.

The gate holds if any normalized control error exceeds 0.18, mean absolute error exceeds 0.04, a closed A cue has jaw above 0.04 or press below 0.70, or a rest cue has jaw above 0.06. These are engineering tolerances for the Portrait cue mapping. The dialogue report gives the face, frame interval, sampled frames, expected seal frames and measured errors.

Inspection and release also decode the first candidate audio stream to mono at 8 kHz for analysis only. Each active one-second window is matched against the isolated line within 250 ms of its expected position. A normalized waveform score below 0.35 or a timing error above one frame puts delivery on hold. The mix_windows_ms_score entries are pairs of offset in milliseconds and match score. The delivery audio itself is untouched. Heavy processing, masking, a different take or repeated sounds may confuse matching. Diagnose the exact line, check timebase, channel routing and synchronization, then rerun from fresh preflight after edits. Never relax thresholds to clear a shot.

The checks measure timing and control fidelity. Watch the final face and listen at normal speed, then inspect closures and releases frame by frame. Verify audible consonants against real lip contact, tongue and teeth clearance, gaze, brows, listener reactions and the emotional emphasis of the line. Require a reviewer to record observations under audio_lips and expressions. Hold on visible sliding, stiff acting, a wrong speaker or a recognition error even if the numbers pass.
