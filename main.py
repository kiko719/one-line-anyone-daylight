import os

LINE = "Before you do anything else, step outside for five minutes of daylight: a fresh start begins with light, not noise."

# The brief caps the advice at 120 characters and one sentence.
assert len(LINE) <= 120, "line exceeds 120 characters"
assert LINE.count(".") == 1 and LINE.endswith("."), "line must be exactly one sentence"

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # Read back and confirm what was written is exactly the entry line.
    with open(path, encoding="utf-8") as f:
        assert f.read() == LINE, "entry.txt does not match the advice line"
    print(LINE)

if __name__ == "__main__":
    main()
