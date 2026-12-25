"""Search Party — a make.fun one-liner entry, attempt 3.

Attempt 1 was abstract and meta and ranked near the bottom, so this
attempt is one concrete visual scene: an hour-long search conducted
with the missing object's own flashlight. The excuse explains the 1%
directly, needs no setup, and the punch lands on the final words.
"""

import os

ENTRY = (
    "My phone's at 1% because I spent an hour using its flashlight "
    "to look for it."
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
