import os

LINE = "Sixty-four entries, zero dollars, and a lessons-learned post longer than the entry itself — the judge learned only that he had learned nothing."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
