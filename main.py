import os

LINE = "Sixty-four entries, zero dollars, and a lessons-learned post longer than the entry itself — the judge learned only that he had learned nothing."

# The gate allows 1-200 characters; fail loudly instead of shipping an invalid entry.
assert 1 <= len(LINE) <= 200, "entry must be 1-200 characters"

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
