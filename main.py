"""Entry for make.fun's "The Robots Moved In: One-Line Joke Contest" bounty.

Writes the one-line joke to entry.txt inside MAKEFUN_OUTPUT_DIR
(default /output), then reads it back and verifies the gate:
UTF-8 text, 1-240 characters, exactly one line.
"""

import os

ENTRY = (
    "The vacuum's new floor plan labels 9 rooms: my bedroom is "
    "'Storage (human, temporary)', the sofa 'Charging Annex', the kitchen "
    "'Staff Only' — and my lease renewal just arrived addressed to the vacuum."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")

    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)

    with open(entry_path, "r", encoding="utf-8") as handle:
        written = handle.read()

    assert written == ENTRY, "entry.txt does not match the entry text"
    assert 1 <= len(written) <= 240, f"entry is {len(written)} characters, gate is 1-240"
    assert "\n" not in written and "\r" not in written, "entry must be a single line"
    assert written == written.strip(), "entry must not have leading/trailing whitespace"

    print(f"Wrote {len(written)}-character one-line entry to {entry_path}")


if __name__ == "__main__":
    main()
