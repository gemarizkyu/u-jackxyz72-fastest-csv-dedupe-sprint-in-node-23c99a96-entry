"""Fastest CSV Dedupe Sprint in Node entry.

Writes one fixed Node program (main.mjs) to entry.txt in the output
directory. The program deduplicates CSV rows in a single scan:
header printed once unchanged, exact duplicate data rows removed
keeping the first occurrence in original order, rows compared as
whole lines, a single trailing empty line ignored, and every
output line ending in a newline. Deterministic: no randomness,
no network, no clock, no input files.
"""

import os

ENTRY = """// main.mjs: one scan, one Set lookup per row.
import {readdirSync,readFileSync,writeFileSync} from 'node:fs';
const name=readdirSync('/input')[0];
// latin1: bytes exact, no UTF-8 validation cost.
const text=readFileSync('/input/'+name,'latin1');
const seen=new Set(),kept=[];
let start=0,header=true;
while(start<text.length){
  let end=text.indexOf('\\n',start);
  if(end<0)end=text.length; // last row may lack '\\n'
  const row=text.slice(start,end); // whole-line compare
  if(header){kept.push(row);header=false;} // header once,
  // unchanged, not in seen: equal data row still counts.
  else{
    const n=seen.size;
    seen.add(row); // one lookup: size grows only if new
    if(seen.size>n)kept.push(row); // first occurrence, in order
  }
  start=end+1;
}
// Trailing '\\n' ends last row: no phantom empty row; a blank
// line before it is real and dedupes as usual.
writeFileSync('/output/'+name.slice(0,-3)+'.out',
  kept.length?kept.join('\\n')+'\\n':'','latin1');
"""


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    assert ENTRY.strip()
    assert ENTRY.startswith("// main.mjs")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or (
        "/output" if os.path.isdir("/output") else "output"
    )
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
