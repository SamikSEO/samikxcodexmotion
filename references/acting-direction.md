# Direct a Portrait performance

For new Studio character shots, create a small beat sheet per shot from the script and blocking. Apply it with direct_acting.py after body blocking and before performance.py, hair dynamics, contact correction and Studio review. It works with the twenty Portrait actors. Use an equivalent manually directed pass for other rigs or approved capture. Never overwrite an approved performance. Do not run on setup, status requests or prompts alone.

## Decide what the actor knows

Identify what the actor expected, what changes their understanding and which physical action gives that away. Assign the moment of discovery to the eyes before turning the head. Avoid synchronizing two performers. For a conversation, mark the word or gesture that changes the listener's intention. Let the listener glance, suppress a response or change posture during the other actor's line. Do not wait mechanically for the end of the line. Use the cast habit in assets/acting/portraits/index.json to choose an action.

For Mae, the customer first seems familiar. She notices the key, recognizes the scratch on it, then chooses to return it. Time the glances to the customer, the mark and the customer's hand. Do not change the expression on every word. Choose a blink at an attention shift, not across the reveal.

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
