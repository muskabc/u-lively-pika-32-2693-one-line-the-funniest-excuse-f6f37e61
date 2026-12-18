"""Write the Late Again? store listing to /output/entry.txt."""

import os
from pathlib import Path

LISTING = """Late Again? turns 8:57 a.m. panic into a boss-ready excuse in ten seconds.
• Culprit: delayed train, defiant toddler, haunted printer, heroic cat
• Believability: plausible to gloriously absurd; tone: sheepish to deadpan
• Output: full message, one-line Slack version, reply if your boss probes
• Memory: never repeats an excuse you've used
Try: “Sorry — my goldfish staged a hunger strike and demanded I negotiate.”
Download Late Again? Be late if you must. Never speechless."""


def main() -> None:
    # Guard the gate's 1-500 character window before touching disk, so a
    # future copy edit that overruns fails loudly here instead of scoring 0.
    if not 1 <= len(LISTING) <= 500 or not LISTING.strip():
        raise ValueError(f"listing is {len(LISTING)} chars; gate allows 1-500")
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    # Write in place: the scorer may pre-create /output under another user,
    # so never delete or replace the directory itself.
    with destination.open("w", encoding="utf-8", newline="\n") as handle:
        handle.write(LISTING)
    try:
        os.chmod(destination, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
