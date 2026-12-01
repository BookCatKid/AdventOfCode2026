from pathlib import Path

script_dir = Path(__file__).resolve().parent
file_path = script_dir / "data.txt"

with open(file_path, "r", encoding="utf-8") as f:
    content = f.read()
