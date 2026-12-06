#!/usr/bin/env python3
"""Machine-Written Warning Labels, One Line Each.

Writes the single-sentence entry to the absolute output path given by
ENTRY_OUTPUT, defaulting to /output/entry.txt. Deterministic: no network,
no file reads, no secrets, no trailing newline.
"""

import os

ENTRY = "WARNING: The human operating this device asked me to write his apology, then graded my remorse as 'needs improvement'."

def main():
    output = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    directory = os.path.dirname(output)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)

if __name__ == "__main__":
    main()
