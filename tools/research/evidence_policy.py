#!/usr/bin/env python3
"""Keep evidence ZIPs out of Git; restore explicitly supplied external archives."""
import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath
import re
import subprocess

ROOT = Path(__file__).resolve().parents[2]


def prohibited(path):
    return path.lower().endswith('.zip') and 'evidence' in path.lower()


def check(repo):
    paths = subprocess.check_output(['git', '-C', str(repo), 'ls-files', '-z']).decode().split('\0')
    found = sorted(p for p in paths if p and prohibited(p))
    return {'overall': 'FAIL' if found else 'PASS', 'scope': 'Git index, including force-added evidence ZIPs',
            'trackedEvidenceZips': found}


def restore(repo, path, from_dir=None):
    manifest = json.loads((repo / 'archives/local-evidence.json').read_text())
    revision = manifest['sourceRevision']
    if manifest.get('format') != 'ui-contracts-local-evidence/1' or not re.fullmatch('[a-f0-9]{40}', revision):
        raise ValueError('Invalid archive manifest')
    if path not in manifest['archives'] or not prohibited(path):
        raise ValueError('Choose one exact archive path from archives/local-evidence.json')
    relative = PurePosixPath(path)
    if relative.is_absolute() or '..' in relative.parts or str(relative) != path:
        raise ValueError('Invalid archive path')
    target = repo / path
    if any(p.is_symlink() for p in [target, *target.parents]):
        raise ValueError('Symlink archive path refused')
    expected = manifest['archives'][path]
    if target.exists():
        data = target.read_bytes()
        restored = False
    else:
        if from_dir is None:
            raise ValueError('External archive required: use restore PATH --from-dir DIRECTORY; Git history is not an archive provider')
        source = Path(from_dir).resolve() / path
        if not source.is_file():
            raise ValueError('Selected archive not found in external directory: ' + str(source))
        data = source.read_bytes()
        restored = True
    if len(data) != expected['bytes'] or hashlib.sha256(data).hexdigest() != expected['sha256']:
        raise ValueError('Archive hash mismatch; refusing to create or overwrite')
    if restored:
        target.parent.mkdir(parents=True, exist_ok=True)
        with target.open('xb') as f:
            f.write(data)
    return {'overall': 'RESTORED' if restored else 'VERIFIED_LOCAL', 'archive': path,
            'sha256': expected['sha256'], 'sourceRevision': revision}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--repo', type=Path, default=ROOT)
    sub = parser.add_subparsers(dest='action', required=True)
    sub.add_parser('check')
    restore_parser = sub.add_parser('restore')
    restore_parser.add_argument('path')
    restore_parser.add_argument('--from-dir', type=Path, help='External directory containing the original archive paths')
    args = parser.parse_args()
    try:
        result = check(args.repo.resolve()) if args.action == 'check' else restore(args.repo.resolve(), args.path, args.from_dir)
        print(json.dumps(result, indent=2))
        return 1 if result['overall'] == 'FAIL' else 0
    except (ValueError, OSError, KeyError, subprocess.CalledProcessError) as error:
        print(json.dumps({'overall': 'BLOCKED', 'detail': str(error)})); return 2


if __name__ == '__main__':
    raise SystemExit(main())
