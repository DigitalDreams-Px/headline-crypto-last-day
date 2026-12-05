#!/usr/bin/env python3
"""The Headline From Crypto's Last Day.

Writes one newspaper headline -- a single line, dark-humour obituary
style -- to /output/entry.txt. Standard library only.
"""

import os

HEADLINE = (
    "CRYPTO, 17, DIES AFTER LONG BATTLE WITH REALITY; "
    "FAMILY REQUESTS DONATIONS IN FIAT"
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 200


def main() -> None:
    headline = HEADLINE.strip()
    if not headline:
        raise SystemExit("headline is empty")
    if "\n" in headline:
        raise SystemExit("headline must be one line")
    if len(headline) > MAX_CHARS:
        raise SystemExit(
            f"headline is {len(headline)} characters, over the {MAX_CHARS} gate"
        )
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(headline)
    print(f"Wrote {len(headline)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
