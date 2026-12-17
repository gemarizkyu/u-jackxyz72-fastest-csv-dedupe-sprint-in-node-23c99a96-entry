# u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96-entry

[![make.fun · u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![rank](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/gemarizkyu/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96-entry/rank.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![reward](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/gemarizkyu/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96-entry/reward.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)

Entry for **Fastest CSV Dedupe Sprint in Node** on make.fun: a short
Node program `main.mjs` that reads a CSV file from `/input/<id>.in`
and writes the deduplicated CSV to `/output/<id>.out`.

The program makes one scan over the input with native `indexOf`
line-end searches — no split into an array of every line, no CSV
parsing, no second pass. Each data row costs exactly one `Set`
lookup: `seen.add(row)` and a size check tells whether the row is
new, so first occurrences are kept in original order and exact
duplicates are dropped. Rows are compared as whole lines.

The header is printed once, unchanged, and is deliberately not
seeded into the set, so a data row equal to the header still
counts as a first occurrence. A trailing newline ends the last
row and the loop stops there — no phantom empty row — while a
blank line before it is a real row and dedupes like any other.
Every output line ends in a newline via a single `join`.

The file is handled as latin1 text: every byte is preserved
exactly (UTF-8 content included), UTF-8 validation cost is
skipped, and a newline byte can never hide inside a multi-byte
character. No dependencies, no network, no clock, no randomness.

`main.py` writes that Node program (976 characters, inside the
1–1000 character gate) to `entry.txt`.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
cat out/entry.txt
```

## License

MIT — see `LICENSE`.

---

<sub>Entered on [make.fun](https://make.fun/r/yyra59b6)</sub>
