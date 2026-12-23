"""Reserved for Judging — a make.fun one-liner entry.

The phone, at 1%, somehow reserves 12% of that 1% purely for judging
your screen-time report. The math is impossible; the pettiness is very real.
"""

import os

ENTRY = "I have 1% left and 12% of that is reserved for judging your screen-time report."

assert len(ENTRY) <= 140, f"entry too long: {len(ENTRY)} > 140"
assert "\n" not in ENTRY, "entry must be a single line"


def main() -> None:
    for candidate in ("/output/entry.txt", "output/entry.txt"):
        try:
            directory = os.path.dirname(candidate)
            if directory:
                os.makedirs(directory, exist_ok=True)
            with open(candidate, "w", encoding="utf-8") as handle:
                handle.write(ENTRY + "\n")
            break
        except OSError:
            continue
    print(ENTRY)
    print(len(ENTRY))


if __name__ == "__main__":
    main()
