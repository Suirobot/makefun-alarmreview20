from pathlib import Path

ENTRY = "Five stars: my alarm clock screams at 6:30 like it caught me stealing, then lets me negotiate nine minutes of parole."

Path("/output").mkdir(parents=True, exist_ok=True)
Path("/output/entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
print(ENTRY)
