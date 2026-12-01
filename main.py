"""Fortune in One Breath — replacement entry.

Writes one fortune-cookie sentence to /output/entry.txt.
Deterministic: no network, no randomness, no clock, no environment input.
The fortune is a fixed constant, written exactly as chosen.
"""

import os

FORTUNE = "The world keeps changing; keep the part of you that knows how to begin again."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    fortune = FORTUNE
    # Gate: UTF-8 text, 1-80 characters, not only whitespace.
    assert isinstance(fortune, str)
    assert 1 <= len(fortune) <= 80, "fortune must be 1-80 characters"
    assert fortune.strip(), "fortune must not be blank"
    assert fortune == fortune.strip(), "fortune must not have leading/trailing whitespace"
    # One single sentence: no line breaks, ends with terminal punctuation.
    assert "\n" not in fortune and "\r" not in fortune, "fortune must be one line"
    assert fortune[-1] in ".!?", "fortune must end a sentence"

    output_dir = os.path.dirname(OUTPUT_PATH)
    os.makedirs(output_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(fortune)
    # Leave the output readable by every user (the grader collects it
    # as a different user than the one this program runs as).
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
