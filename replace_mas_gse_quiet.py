"""Replace MASGSE with MASGSE in all file contents. No print to avoid Unicode errors."""
from pathlib import Path

root = Path(__file__).resolve().parent
skip_dirs = {".git", "node_modules", "__pycache__", ".cursor"}
for f in root.rglob("*"):
    if not f.is_file() or any(s in f.parts for s in skip_dirs):
        continue
    try:
        text = f.read_text(encoding="utf-8", errors="replace")
        if "MASGSE" not in text:
            continue
        f.write_text(text.replace("MASGSE", "MASGSE"), encoding="utf-8")
    except Exception:
        pass
