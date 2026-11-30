#!/usr/bin/env python3
"""Verify a research run and optionally extract only explicitly selected members."""
import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath
import stat
import zipfile


def stream_digest(stream):
    value = hashlib.sha256()
    for block in iter(lambda: stream.read(1024 * 1024), b''):
        value.update(block)
    return value.hexdigest()


def digest(path):
    with path.open('rb') as stream:
        return stream_digest(stream)


def checked_archive(run):
    record = json.loads((run / 'run.json').read_text())['evidence']
    archive = run / record['archive']
    manifest = run / record['manifest']
    if digest(archive) != record['sha256'] or digest(manifest) != record['manifestSha256']:
        raise ValueError('Archive or manifest hash mismatch')
    files = json.loads(manifest.read_text())['files']
    with zipfile.ZipFile(archive) as data:
        names = data.namelist()
        if len(names) != len(set(names)) or set(names) != set(files):
            raise ValueError('Archive member list mismatch')
        for info in data.infolist():
            path = PurePosixPath(info.filename)
            if path.is_absolute() or '..' in path.parts or '\\' in info.filename or stat.S_ISLNK(info.external_attr >> 16):
                raise ValueError('Unsafe archive member')
            with data.open(info) as stream:
                if stream_digest(stream) != files[info.filename]:
                    raise ValueError(f'Member hash mismatch: {info.filename}')
    return archive, files


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('run', type=Path)
    parser.add_argument('--member', action='append', default=[], help='Exact member to extract; repeatable')
    parser.add_argument('--prefix', action='append', default=[], help='Explicit directory prefix to extract')
    parser.add_argument('--out', type=Path, help='New directory; existing paths are never overwritten')
    args = parser.parse_args()
    try:
        archive, files = checked_archive(args.run)
        selected = set(args.member)
        for prefix in args.prefix:
            selected.update(n for n in files if n.startswith(prefix.rstrip('/') + '/'))
        if selected - files.keys():
            raise ValueError('Requested member not in manifest')
        if (args.member or args.prefix) and not selected:
            raise ValueError('Selection is empty')
        if selected and args.out is None:
            raise ValueError('Extraction requires --out')
        if args.out is not None:
            if not selected:
                raise ValueError('Extraction requires an explicit member or prefix')
            # A newly created root excludes existing symlinks and accidental overwrites.
            args.out.mkdir(parents=True, exist_ok=False)
            destination = args.out.resolve()
            with zipfile.ZipFile(archive) as data:
                for name in sorted(selected):
                    target = destination.joinpath(*PurePosixPath(name).parts)
                    target.parent.mkdir(parents=True, exist_ok=True)
                    with data.open(name) as source, target.open('xb') as output:
                        while block := source.read(1024 * 1024):
                            output.write(block)
        print(json.dumps({'verifiedMembers': len(files), 'extractedMembers': len(selected)}))
    except (OSError, ValueError, KeyError, zipfile.BadZipFile) as error:
        parser.exit(1, str(error) + '\n')


if __name__ == '__main__':
    main()
