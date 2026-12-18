"""Write the Late Again? store listing to /output/entry.txt."""

import os
from pathlib import Path

LISTING = """Late Again? — excuses ready before your boss asks.
Turn a panicked 8:57 a.m. into a sendable line in ten seconds.
• Pick a culprit: delayed train, defiant toddler, haunted printer
• Tune the tone: sheepish, professional, or deadpan
• Get a polished excuse, a short Slack version, and a follow-up if questioned
Sample: “Sorry I'm late — my goldfish staged a hunger strike, and I was the only negotiator it trusted.”
Download Late Again? and arrive late, never speechless."""


def main() -> None:
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(LISTING, encoding="utf-8")
    try:
        os.chmod(destination, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
