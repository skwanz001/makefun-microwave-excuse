"""The Microwave's Best Excuse — entrypoint.

Strategy: the microwave does not apologise. It is a tired shift worker
doing exactly the job on its label, and it blames the division of labour:
the plate got the heat, the food refused it. Deadpan, short, kitchen
friendly — the plate turning the whole time is the alibi, not the crime.

The line is a single sentence chain, 85 characters, well under the
280-character cap. It is baked into the program as a constant so the
output is identical on every run, in every sandbox.
"""

import os

# The entry: one line, the microwave's excuse. Plate warm, food cold,
# and the microwave only promises rotations, never miracles.
ENTRY = "The plate came out warm. The food came out cold. I don't do miracles. I do rotations."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # The gate refuses anything outside 1-280 characters, so enforce it
    # here instead of trusting the constant: a bad line fails loudly
    # in our own run, never silently in the grader's sandbox.
    line = ENTRY.strip()
    if not 1 <= len(line) <= 280:
        raise ValueError(f"entry is {len(line)} characters, must be 1-280")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
