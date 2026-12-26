from pathlib import Path

ENTRY = "Marcus, you spent 88% on strangers folding fitted sheets at 2 a.m. — the last 12% is mine, and I'm not funding the sequel."

print(ENTRY)
try:
    Path("/output/entry.txt").write_text(ENTRY, encoding="utf-8")
except OSError:
    pass
