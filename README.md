# One-Pass Buffer-Scan CSV Dedupe in Node

[![make.fun bounty](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![rank](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/recx82-ship-it/csv-dedupe-makefun-20261217/rank.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![reward](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/recx82-ship-it/csv-dedupe-makefun-20261217/reward.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)

Entry for the make.fun bounty "Fastest CSV Dedupe Sprint in Node".
`main.py` writes the entry text: `main.mjs`, a short Node program that
reads a CSV file from `/input/<id>.in` and writes the deduplicated CSV to
`/output/<id>.out`.

The dedupe is one pass over the raw Buffer, scanning for newline bytes -
no split array, no regex, no field parsing. Whole lines go into a `Set`;
the header is emitted once unchanged, exact duplicate data rows are
dropped keeping the first occurrence in original order, a single trailing
empty line is ignored, CRLF is tolerated, and every output line ends in a
newline. The `<id>` comes from the command-line argument, or is found from
the `.in` file waiting in `/input`.

Run `python3 main.py` to write `/output/entry.txt` (under the
1000-character cap).
