"""Gerald's Entire Ocean — one-sentence excuse, spoken by the bus itself.

Writes the single sentence to /output/entry.txt (the make.fun gate:
UTF-8 text, 1 to 280 characters). Deterministic, no network, no input.
"""

import os

SENTENCE = (
    "I know I sailed right past your stop while you waved, but braking "
    "would have sloshed the goldfish bowl on the front "
    "passenger's knees, and I refused to be the bus that spilled "
    "Gerald's entire ocean."
)


def main() -> None:
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "output"
        os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
