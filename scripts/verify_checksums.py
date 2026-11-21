#!/usr/bin/env python3
from pathlib import Path
import hashlib
import sys

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "docs" / "SHA256SUMS.txt"
failed = []
checked = 0

for line in MANIFEST.read_text(encoding="utf-8").splitlines():
    line = line.strip()
    if not line or line.startswith("#"):
        continue
    expected, rel = line.split(None, 1)
    rel = rel.lstrip("*")
    path = ROOT / rel
    if not path.is_file():
        failed.append((rel, "MISSING"))
        continue
    actual = hashlib.sha256(path.read_bytes()).hexdigest()
    checked += 1
    if actual != expected:
        failed.append((rel, "HASH_MISMATCH"))

print(f"Checked: {checked}")
if failed:
    for rel, status in failed:
        print(f"{status}: {rel}")
    sys.exit(1)
print("All listed SHA-256 checksums match.")
