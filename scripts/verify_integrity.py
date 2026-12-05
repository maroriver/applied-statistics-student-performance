"""Verify distribution file hashes relative to the repository root."""
from pathlib import Path
import hashlib
root=Path(__file__).resolve().parents[1]
manifest=root/'metadata/SHA256SUMS.txt'
rows=[line.split('  ',1) for line in manifest.read_text().splitlines() if line.strip()]
assert len(rows)==len({name for _,name in rows}), 'Duplicate manifest path'
errors=[]
for expected,name in rows:
    p=(root/name).resolve()
    if not p.is_relative_to(root) or not p.is_file() or hashlib.sha256(p.read_bytes()).hexdigest()!=expected:
        errors.append(name)
print(f'{len(rows)-len(errors)}/{len(rows)} files verified')
if errors: raise SystemExit('Checksum mismatch: '+', '.join(errors))
