import os

# One moment, one lesson, addressed to the future self.
LETTER = """Dear future me,

Remember the night you refreshed the chart at 3 a.m., again at 3:04, again
at 3:07 — not because anything had changed, but because looking felt like
doing something. That was the lesson, and it cost you a month of sleep:
you were not investing that night, you were renting hope by the hour.

So here is the rule I am leaving you, plain as I can make it: only ever
put in an amount you can forget about until morning. If a position needs
you awake, it is too big, whatever the chart says. Close the app, make
tea, let the market do its worst without an audience.

You survived that night. Sleep is the position now. Hold it.

— you, from the far side of 3 a.m.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LETTER)


if __name__ == "__main__":
    main()
