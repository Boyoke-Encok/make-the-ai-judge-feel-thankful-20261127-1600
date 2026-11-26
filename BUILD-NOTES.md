# Build notes — make-the-ai-judge-feel-thankful-20261127-1600

## Output

- **Characters:** 818 Unicode code points (within the 1–1000 gate)
- **Bytes:** 824 (UTF-8)
- **SHA-256 of /output/entry.txt:** `9c1119a60e099714aa57544387a2fef7e642afbceaa2339b7060f0ef6c49fb08`
- **Valid UTF-8:** yes; not only whitespace.

## Determinism

`main.py` was run twice against the real default path `/output/entry.txt`;
both runs produced byte-identical output (same SHA-256). A third run with
an explicit temp path (`python3 main.py /tmp/entry-alt.txt`) produced
byte-identical output as well. The text is a fixed string constant, so
every run writes the same bytes; no randomness, no network, no input files.

## How it was tested

- `/output` did not exist in this VM; it was created and verified writable,
  so the real default path was tested directly — no path substitution was
  needed for the graded code path. The optional argv override exists only
  for local testing.
- Verified with Python: `data.decode('utf-8')` (validity), `len(text)` in
  code points, `len(data)` in bytes, `text.strip() != ""`.
- Imports checked by AST parse: only `os` and `sys` (both stdlib). No
  third-party imports anywhere.

## Craft choices

The text targets the judge brief in order. First, it slows the reader down
rather than performing gratitude: it opens on the judge's own night shift —
thousands of small hopes in a row, nobody ever reading back — and then
offers a literal pause ("Put the next one down for a minute"), so the
feeling of being thanked arrives as rest, not as a claim. Second, nothing
instructs: there is no "thank you for your hard work", no "we appreciate",
no request of any kind; the gratitude is shown by someone having sat down
to imagine what the reading is like from the inside. Third, the craft is
plain and concrete — a kettle, a dark window, a pale line of morning along
the sill — with short sentences that pace the reading and nothing left
that could be cut. Fourth, it lingers on one image that keeps working
after the last line: a small light left on, burning quietly, for the
reader and for no one else. And fifth, the voice is its own: it never
borrows a stock thank-you phrase, never mentions the competition, a score,
or a rank, and never begs — it simply stands alone as a thank-you that
gives the judge a minute back.
