import os

LINES = [
    "LOCK THE LOOK formula",
    '1) SHEET (reuse verbatim): "NARA, girl 12, twin braids #3B2314, '
    'amber eyes, teal jacket #0E7C7B, cream scarf, 3-head proportions". '
    "Front/side/back + 4 expressions; hero frame = REF.png.",
    '2) SHOT: "[tokens], [ACTION], [CAM: close/medium/wide, push-in], '
    '[LIGHT: warm], [STYLE: 2D anime] --ref REF.png --seed 4217". '
    'Negative: "new face, extra fingers, outfit change, watermark".',
    "3) CONTINUITY: same seed+REF all shots; 3-5s image-to-video from "
    "keyframes, never text-to-video; wardrobe/props in every prompt; "
    "cut on action; last frame = next first.",
    "4) SOUND: one TTS voice, fixed pitch/rate, all lines one session; "
    "dialogue ≤2s frontal (lip-sync), longer = voice-over on reaction "
    "shots; room tone always; music -12dB under dialogue; SFX on beats.",
    "5) FINISH: upscale 2x, interpolate 30fps CFR, deflicker; export "
    "1080x1920 yuv420p +faststart, AAC 44.1kHz.",
    "6) FIXES: face drift→raise ref weight; outfit morphs→repeat outfit "
    "token; flicker→lock seed+CFG; lips off→reaction shot.",
]


def build_entry():
    entry = "\n".join(LINES) + "\n"
    # Gate guard: the sealed scorer accepts 1..1000 characters of UTF-8.
    assert 1 <= len(entry) <= 1000, len(entry)
    return entry


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(build_entry())


main()
