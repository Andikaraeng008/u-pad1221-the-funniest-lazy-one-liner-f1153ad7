# The Funniest Lazy One-Liner: even the dust gets its laps in (67/200).
from pathlib import Path

LINE = "I bought a robot vacuum so even my dust could do more laps than me."

Path("/output").mkdir(parents=True, exist_ok=True)
Path("/output/entry.txt").write_text(f"{LINE}\n", encoding="utf-8")
