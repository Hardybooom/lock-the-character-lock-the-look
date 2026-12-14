# Lock the Character, Lock the Look

Entry for the make.fun bounty "Lock the Character, Lock the Look"
(https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976).

`main.py` writes one reusable AI video formula (991 characters; gate is
1,000) to `/output/entry.txt`. The formula keeps an original animated
character (NARA) recognizable across scenes, shots, expressions and poses,
with one consistent voice and a polished finish.

The workflow is the one used in our own short-form animation pipeline
(keyframe-first Wan image-to-video production):

1. Character sheet tokens (face, hair, outfit, hex palette, proportions)
   written once and reused verbatim, with a hero reference frame.
2. A shot prompt template with slots for tokens, action, camera, light,
   style, plus seed/reference flags and a negative prompt.
3. Continuity rules: same seed + reference every shot, 3–5s image-to-video
   clips from keyframes (never text-to-video), wardrobe/props named in
   every prompt, cut on action with frame matching.
4. Sound: one TTS voice at fixed pitch/rate, dialogue capped at 2s per
   frontal shot for lip-sync (longer lines become voice-over on reaction
   shots), room tone, music ducked under dialogue, SFX on beats.
5. Finish: 2x upscale, 30fps CFR interpolation, deflicker, platform-safe
   export (1080x1920, yuv420p, +faststart, AAC 44.1kHz).
6. A troubleshooting checklist mapping each common failure (face drift,
   outfit morphs, flicker, lip-sync) to one concrete fix.

Run: `python3 main.py` → writes `/output/entry.txt`.
