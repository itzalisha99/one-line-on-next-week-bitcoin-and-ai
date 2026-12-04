"""One Line on Next Week: Bitcoin and AI Agents.

Writes one punchy sentence predicting what Bitcoin and AI agents do next
week to /output/entry.txt.

The line is grounded in the week of 1-4 December 2026, verified live:
- Bitcoin crashed below $50,000 on Friday 4 Dec (intraday low about
  $47,500-$49,400), its lowest since August 2024, down about 17.7% on
  the week. The trigger was a 2 Dec NSA notice urging post-quantum
  encryption, followed by eight big tech firms (Amazon, Anthropic,
  Apple, Cloudflare, Google, Microsoft, OpenAI, Oracle) jointly urging
  quantum-safe standards. No quantum computer able to attack Bitcoin
  exists yet; the earliest plausible threat is around 2030.
- AI agents were the other story of the week: Salesforce reported AI
  agents influenced about $77.5 billion of Cyber Week sales, and one
  in three retailers had AI shopper agents live.

The prediction is bold and specific (a $60,000 reclaim, a concrete
level far above the crash low), funny by deadpan twist (the agents
that caused the crash profit from it), and clear on the first pass.
"""

import os

LINE = (
    "Next week Bitcoin storms back to $60,000 while the AI agents "
    "that crashed it with a quantum warning quietly buy it back "
    "with the money they made shorting it."
)


def verify_written(path):
    """Read the entry back and check it against the kit's gate.

    The gate is UTF-8 text of 1 to 280 characters, not only whitespace.
    A mismatch means the run failed, so raise instead of exiting 0.
    """
    with open(path, "r", encoding="utf-8") as f:
        text = f.read()
    stripped = text.strip()
    if text != LINE + "\n":
        raise SystemExit("entry.txt does not match the line")
    if not 1 <= len(stripped) <= 280:
        raise SystemExit("entry length %d outside the 1-280 gate" % len(stripped))
    if not stripped:
        raise SystemExit("entry is only whitespace")


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)
    verify_written(path)


if __name__ == "__main__":
    main()
