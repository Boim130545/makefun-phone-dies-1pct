"""One-line joke entry for make.fun Phone Dies at 1% contest."""

import os

JOKE = "At 1%, my phone doesn't die—it just saves its last breath to autocorrect 'Goodbye' into 'Goat cheese'."


def write_entry() -> None:
    """Validate joke constraints and write to /output/entry.txt."""
    assert isinstance(JOKE, str), "Joke must be a string"
    stripped = JOKE.strip()
    assert "\n" not in stripped, "Joke must be exactly one line"
    assert 1 <= len(stripped) <= 140, f"Joke length {len(stripped)} out of range (1-140)"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE + "\n")


if __name__ == "__main__":
    write_entry()
