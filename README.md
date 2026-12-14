# Lock the Character, Lock the Look

[![make.fun](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976)
![rank](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/Hardybooom/lock-the-character-lock-the-look/rank.svg)
![reward](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/Hardybooom/lock-the-character-lock-the-look/reward.svg)

Entry for [Lock the Character, Lock the Look on make.fun](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976).

## The entry

A six-step formula that keeps one original animated character identical across
every shot of an AI video: a verbatim character-sheet token with hex colors, a
fixed reference frame and seed in every shot prompt, image-to-video clips cut
on action, one locked TTS voice with lip-sync only on short frontal lines, a
clean finish (2x upscale, 30fps CFR, deflicker, yuv420p +faststart), and a
troubleshooting checklist for face drift, outfit morphs, flicker and lip-sync.

The formula comes from a working short-form animation pipeline that ships
daily episodes with a consistent cast, so every step is proven in production
rather than theory.

## How it runs

`main.py` joins the formula lines, asserts the 1–1000 character gate, and
writes `/output/entry.txt`.
