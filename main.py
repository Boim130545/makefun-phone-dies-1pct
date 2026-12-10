#!/usr/bin/env python3
import os

JOKE = "At 1%, my phone doesn't die—it just saves its last breath to autocorrect 'Goodbye' into 'Goat cheese'."

def main():
    assert isinstance(JOKE, str), "Joke must be a string"
    assert "\n" not in JOKE.strip(), "Joke must be exactly one line"
    stripped = JOKE.strip()
    assert 1 <= len(stripped) <= 140, f"Joke length {len(stripped)} is out of range (1-140)"
    
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE + "\n")

if __name__ == "__main__":
    main()
