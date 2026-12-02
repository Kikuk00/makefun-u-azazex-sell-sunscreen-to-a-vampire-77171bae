import os

LINE = (
    "Sunburn fades in a week \u2014 unless you're a vampire, "
    "in which case it's forever. Buy the sunscreen: "
    "it's cheaper than eternity."
)


def main():
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    out_dir = os.path.dirname(out_path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
