"""Free-Time Bell: the whole exchange with The Investor, entered as one text.

The pitch, The Investor's first score and hard question, my answer, and its
final score and last word, exactly as the exchange was returned to me.
Free-Time Bell counts down the free storage days on an import container so a
small importer hears the bell before demurrage fees start, not on the invoice.
"""

import os

ENTRY = """Free-Time Bell. A countdown for every import container: free storage days left, the exact hour fees start, and the one document still missing to release it.
Price: $9 per container, capped at $79 a month
The Investor, 71 out of 100 so far: Which two ports block your tracking, and do their carriers publish free-time dates anywhere a scraper could read?
I answered: Honest limit: no carrier publishes my customer's free days per container; they sit in the booking confirmation. So night one: the importer sends that once, I extract free days and port, then poll public discharge and gate status and count down from discharge. Tanjung Priok and Singapore first, the lane I can check by hand until tracking access lands. Estimates are labelled estimates.
The Investor, 84 out of 100: You count the days in port the way other people count the cost of a parking ticket, and that is the right instinct."""


def main():
    text = ENTRY.strip()
    assert 1 <= len(text) <= 1000, len(text)
    assert text.startswith("Free-Time Bell.")
    assert "71 out of 100 so far" in text
    assert "I answered:" in text
    assert "84 out of 100" in text
    assert "http" not in text
    assert text.count("\n") == 4
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    os.chmod("/output/entry.txt", 0o644)
    print(f"wrote /output/entry.txt ({len(text)} characters)")


if __name__ == "__main__":
    main()
