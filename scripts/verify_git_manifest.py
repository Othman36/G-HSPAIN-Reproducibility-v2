#!/usr/bin/env python3
"""Confirm every checksum-manifest file exists in the Git index with exact bytes."""
from pathlib import Path
import hashlib
import subprocess
import sys

root = Path(__file__).resolve().parents[1]
manifest = root / 'docs' / 'SHA256SUMS.txt'
def git(*args):
    return subprocess.check_output(['git', '-C', str(root), *args])
errors=[]
n=0
for line in manifest.read_text(encoding='utf-8').splitlines():
    if not line.strip() or line.lstrip().startswith('#'):
        continue
    expected, rel = line.split(None, 1)
    rel = rel.lstrip('*')
    n += 1
    try:
        content = git('show', ':'+rel)
    except subprocess.CalledProcessError:
        errors.append((rel,'not indexed'))
        continue
    if hashlib.sha256(content).hexdigest()!=expected:
        errors.append((rel,'indexed bytes differ'))
try:
    if git('show', ':docs/SHA256SUMS.txt') != manifest.read_bytes():
        errors.append(('docs/SHA256SUMS.txt','indexed manifest differs'))
except subprocess.CalledProcessError:
    errors.append(('docs/SHA256SUMS.txt','not indexed'))
print(f'Checked {n} indexed files and the manifest.')
for error in errors:
    print(*error, sep=': ')
if errors:
    sys.exit(1)
print('All checksum-listed Git index bytes match.')
