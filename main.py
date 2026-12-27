import os

LINE = (
    "Sorry — my 6:00 alarm rang, my 3-year-old picked up, "
    "whispered 'Daddy's dead' to my boss, and HR sent flowers "
    "and killed my badge. I clocked in as a ghost."
)


def main():
    assert 1 <= len(LINE) <= 160, len(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
