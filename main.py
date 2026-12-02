import os

# Angle: for a vampire a sunburn never fades, so the pitch is cost —
# eternity is expensive, sunscreen is cheap.
HOOK = "Sunburn fades in a week \u2014 unless you're a vampire, "
PITCH = "in which case it's forever. Buy the sunscreen: "
PUNCHLINE = "it's cheaper than eternity."

LINE = HOOK + PITCH + PUNCHLINE

# Gate: a one-liner must be one line of 1-199 chars.
assert 1 <= len(LINE) <= 199, f"one-liner is {len(LINE)} chars (limit 199)"
assert "\n" not in LINE, "one-liner must be a single line"


def main():
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    out_dir = os.path.dirname(out_path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
