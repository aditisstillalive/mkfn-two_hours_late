"""Two Hours Late, One Perfect Excuse: writes one text to the boss to /output/entry.txt."""
import os

# Woke 2 hours late, and the sleeping self already answered the boss.
EXCUSE = 'Sorry, just woke at 10:58 to my own reply to your 9am email: "Sounds great, on it!" On WHAT? Leaving now.'

MAX_WORDS = 25
MAX_CHARS = 180
# The brief marks the stock lines down: keep them out of the text.
CLICHES = ("alarm", "traffic", "overslept", "oversleep", "flat tyre", "flat tire")


def main() -> None:
    text = EXCUSE.strip()
    assert 1 <= len(text) <= MAX_CHARS, len(text)
    assert len(text.split()) <= MAX_WORDS, len(text.split())
    assert not any(c in text.lower() for c in CLICHES), "cliche"
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
