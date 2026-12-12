import os

ENTRY = (
    "Cabbage, butter, Parmesan: sear 2cm wedges in hot foaming butter 4 min a side, "
    "roast 220C 18 min, shower 30g Parmesan \u2014 crisp-edged, nutty, steakhouse-rich."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
