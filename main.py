"""Write the SOL price call to /output/entry.txt."""

import os

# The call stays inside the 300-character gate and two sentences.

CALL = (
    "SOL closes tomorrow at $59.70, not on a bounce: BTC broke $49,000, "
    "longs pay +0.01%/8h into $12.5M of liquidations vs $4.4M of shorts, "
    "and $62.35 flipped to resistance. Wrong only on a close above $62.35."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(CALL)


if __name__ == "__main__":
    main()
