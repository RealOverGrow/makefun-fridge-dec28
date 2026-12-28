import os

LINE = "For nine years I hid your ring in the butter dish and two pregnancy tests behind the pickles; call me noisy again and I tell your mother everything."
assert LINE.isascii()
assert 1 <= len(LINE) <= 195

def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
