"""Check SHA-256 for all release candidate files."""
import hashlib
from pathlib import Path, PurePosixPath
root=Path(__file__).resolve().parents[1]
lines=(root/'SHA256SUMS.txt').read_text().splitlines()
seen=set()
for row in lines:
    expected,name=row.split('  ',1)
    p=PurePosixPath(name)
    if p.is_absolute() or '..' in p.parts or name in seen: raise RuntimeError('Invalid manifest path '+name)
    seen.add(name)
    h=hashlib.sha256()
    with (root/name).open('rb') as f:
        for b in iter(lambda:f.read(1024*1024),b''):h.update(b)
    if h.hexdigest()!=expected: raise RuntimeError('Checksum mismatch '+name)
print(f'PASS: {len(seen)} package files match SHA-256 manifest')
