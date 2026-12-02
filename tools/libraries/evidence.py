#!/usr/bin/env python3
"""Lossless local archives for upstream sources and historical evidence."""
import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath
import re
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

ROOT = Path(__file__).resolve().parents[2]


def sha(data):
    return hashlib.sha256(data).hexdigest()


def selected(path):
    p = PurePosixPath(path).parts
    return (len(p) > 2 and p[0] == 'sources') or p[:2] == ('validation', 'history') or (len(p) > 4 and p[0] == 'components' and p[2:4] == ('validation', 'history'))


def locations(repo, library):
    if not re.fullmatch(r'[a-z][a-z0-9]*(?:-[a-z0-9]+)*', library):
        raise ValueError('Invalid library id')
    return repo / 'libraries' / library, repo / 'archives' / library


def safe_target(root, relative):
    p = PurePosixPath(relative)
    if p.is_absolute() or '..' in p.parts or str(p) != relative or not selected(relative):
        raise ValueError('Invalid evidence path: ' + relative)
    target = root.joinpath(*p.parts)
    if any(x.is_symlink() for x in [target, *target.parents]):
        raise ValueError('Evidence paths must not contain symlinks')
    return target


def restore(repo, library):
    root, archive = locations(repo, library)
    descriptor = archive / 'evidence.json'
    if not descriptor.exists():
        return {'files': 0, 'restored': 0}
    metadata = json.loads(descriptor.read_text())
    packed = archive / 'evidence.zip'
    if not packed.is_file():
        raise ValueError('Local evidence ZIP missing; see archives/README.md and tools/research/evidence_policy.py restore')
    if metadata.get('format') != 'ui-contracts-evidence/1' or metadata.get('library') != library or sha(packed.read_bytes()) != metadata['sha256']:
        raise ValueError('Evidence archive does not match descriptor')
    pending = []
    with ZipFile(packed) as z:
        inventory = json.loads(z.read('inventory.json'))
        names = z.namelist()
        if len(set(names)) != len(names) or set(names) != {'inventory.json', *inventory} or len(inventory) != metadata['files']:
            raise ValueError('Evidence inventory mismatch')
        # Validate the entire archive and existing files before writing anything.
        for relative, expected in inventory.items():
            target = safe_target(root, relative)
            data = z.read(relative)
            if sha(data) != expected['sha256'] or len(data) != expected['bytes']:
                raise ValueError('Corrupt evidence: ' + relative)
            if target.exists():
                if not target.is_file() or sha(target.read_bytes()) != expected['sha256']:
                    raise ValueError('Existing evidence differs; refusing overwrite: ' + relative)
            else:
                pending.append((target, data))
    for target, data in pending:
        target.parent.mkdir(parents=True, exist_ok=True)
        with target.open('xb') as f:
            f.write(data)
    return {'files': len(inventory), 'restored': len(pending)}


def pack(repo, library):
    root, archive = locations(repo, library)
    # Restore older records first; drift or accidental deletion must not silently lose evidence.
    restore(repo, library)
    entries = {}
    for path in sorted(root.rglob('*')):
        relative = path.relative_to(root).as_posix()
        if not selected(relative) or path.name == '.DS_Store' or '__pycache__' in path.parts:
            continue
        safe_target(root, relative)
        if path.is_file():
            entries[relative] = path.read_bytes()
    inventory = {p: {'sha256': sha(data), 'bytes': len(data)} for p, data in entries.items()}
    archive.mkdir(parents=True, exist_ok=True)
    temporary = archive / 'evidence.zip.tmp'
    with ZipFile(temporary, 'w', compression=ZIP_DEFLATED, compresslevel=9) as z:
        for p, data in [('inventory.json', (json.dumps(inventory, sort_keys=True, separators=(',', ':')) + '\n').encode()), *entries.items()]:
            info = ZipInfo(p, date_time=(1980, 1, 1, 0, 0, 0))
            info.compress_type = ZIP_DEFLATED
            info.external_attr = 0o100644 << 16
            z.writestr(info, data, compresslevel=9)
    temporary.replace(archive / 'evidence.zip')
    metadata = {'format': 'ui-contracts-evidence/1', 'library': library, 'files': len(entries), 'bytes': sum(map(len, entries.values())), 'sha256': sha((archive / 'evidence.zip').read_bytes())}
    (archive / 'evidence.json').write_text(json.dumps(metadata, indent=2) + '\n')
    return metadata


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('action', choices=['pack', 'restore'])
    p.add_argument('--library', required=True)
    p.add_argument('--repo', type=Path, default=ROOT)
    a = p.parse_args()
    print(json.dumps(globals()[a.action](a.repo.resolve(), a.library), indent=2))
