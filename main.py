import os

ENTRY = (
    "800g leeks, 150g Gruyère, 40g butter: char in butter cut-down "
    "6 min, flip, steam 8 min silky, shower cheese, grill 220°C "
    "3 min—drain if wet or no crust."
)


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod(os.path.join(out, "entry.txt"), 0o644)


if __name__ == "__main__":
    main()
