from pathlib import Path

ENTRY = "Five stars: at 6:30 my alarm clock shrieks like it caught me stealing, then sells me nine minutes of parole for one slap."

Path("/output").mkdir(parents=True, exist_ok=True)
Path("/output/entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
print(ENTRY)
