"""Reserved for Judging — a make.fun one-liner entry, attempt 2.

The phone did not die heroically. It spent its final percent on a
secret errand nobody asked it to run, then reported back like an
accomplice who expects gratitude for the damage. One concrete
scene, one short verdict, one smug sign-off: the punch lands last.
"""

import os

ENTRY = (
    "I used my last 1% to check if your ex still has that beach "
    "photo up. They do. You're welcome."
)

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
