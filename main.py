"""Satu emoji untuk pasar hari ini: BTC anjlok dari ~$59k ke $40.8k lalu
pantul ke ~$43.5k dalam hitungan hari — naik-turunnya persis wahana
rollercoaster. Emoji 🎢 menangkap hari itu tanpa satu kata pun."""

import os
from pathlib import Path

EMOJI = "🎢"


def pick_market_emoji() -> str:
    """Satu emoji yang merangkum pasar 6 Des 2026: BTC crash ke $40.8k
    lalu pantul ke ~$43.5k — sehari penuh jungkir balik."""
    return EMOJI


def main() -> None:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    entry = pick_market_emoji()
    assert len(entry) == 1, "entry harus tepat satu emoji"
    (out_dir / "entry.txt").write_text(entry, encoding="utf-8")
    print(entry)


if __name__ == "__main__":
    main()
