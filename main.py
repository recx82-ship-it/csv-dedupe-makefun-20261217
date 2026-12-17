#!/usr/bin/env python3
"""Writes the entry text: main.mjs, a one-pass Node CSV dedupe program.

The program reads /input/<id>.in (id from argv, else the .in file found
there) and writes /output/<id>.out: header once unchanged, exact
duplicate data rows dropped, first occurrence and order kept, rows
compared as whole lines, one trailing empty line ignored, every output
line newline-terminated. A single Buffer scan plus a Set of line strings
is the fastest simple shape in Node: no split array, no per-row regex,
no field parsing.
"""
import os

ENTRY = """// main.mjs - one-pass CSV dedupe: header once, exact duplicate data
// rows dropped, first occurrence and original order kept.
import { readFileSync, writeFileSync, readdirSync } from 'node:fs';
const id = process.argv[2] ??  // else the .in file waiting in /input
  readdirSync('/input').find(f => f.endsWith('.in'))?.slice(0, -3);
const buf = readFileSync(`/input/${id}.in`);
const seen = new Set(), out = [];
let start = 0, header = true;
for (let i = 0; i <= buf.length; i++) {
  if (i < buf.length && buf[i] !== 10) continue;   // scan to newline
  let end = i;
  if (end > start && buf[end - 1] === 13) end--;   // tolerate CRLF
  const line = buf.toString('utf8', start, end);
  start = i + 1;
  if (i === buf.length && line === '') break;      // trailing empty line
  if (header) { header = false; out.push(line); continue; }
  if (!seen.has(line)) { seen.add(line); out.push(line); }
}
writeFileSync(`/output/${id}.out`, out.length ? out.join('\\n') + '\\n' : '');
"""

os.makedirs("/output", exist_ok=True)
try:
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
except OSError:
    with open("entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
print("wrote entry.txt", len(ENTRY), "characters")
