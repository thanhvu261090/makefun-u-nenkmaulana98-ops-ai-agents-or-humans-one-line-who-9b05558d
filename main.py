import os

ENTRY = "By 2027, AI agents earn more: they never sleep, never strike, and invoice while humans are still drafting the email."

def validate(text):
    # Gate: one line, 1-280 chars, not only whitespace.
    lines = text.splitlines()
    assert len(lines) == 1, "entry must be exactly one line"
    assert 1 <= len(text) <= 280, "entry must be 1-280 characters"
    assert text.strip(), "entry must not be only whitespace"
    return text

def main():
    entry = validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(entry)
    print(entry)

if __name__ == "__main__":
    main()
