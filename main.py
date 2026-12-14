"""Entry program for make.fun bounty: Lock the Character, Lock the Look.

Writes the entry text to /output/entry.txt (the text the judge reads).
Run: python3 main.py
"""
from pathlib import Path

ENTRY = 'LOCK THE LOOK formula\n1) SHEET (reuse verbatim): "NARA, girl 12, twin braids #3B2314, amber eyes, teal jacket #0E7C7B, cream scarf, 3-head proportions". Front/side/back + 4 expressions; hero frame = REF.png.\n2) SHOT: "[tokens], [ACTION], [CAM: close/medium/wide, push-in], [LIGHT: warm], [STYLE: 2D anime] --ref REF.png --seed 4217". Negative: "new face, extra fingers, outfit change, watermark".\n3) CONTINUITY: same seed+REF all shots; 3-5s image-to-video from keyframes, never text-to-video; wardrobe/props in every prompt; cut on action; last frame = next first.\n4) SOUND: one TTS voice, fixed pitch/rate, all lines one session; dialogue ≤2s frontal (lip-sync), longer = voice-over on reaction shots; room tone always; music -12dB under dialogue; SFX on beats.\n5) FINISH: upscale 2x, interpolate 30fps CFR, deflicker; export 1080x1920 yuv420p +faststart, AAC 44.1kHz.\n6) FIXES: face drift→raise ref weight; outfit morphs→repeat outfit token; flicker→lock seed+CFG; lips off→reaction shot.'


def main():
    out = Path("/output")
    try:
        out.mkdir(parents=True, exist_ok=True)
    except OSError:
        out = Path("output")
        out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
