#!/usr/bin/env python3
"""Read selected JSON Pointer values from a hash-bound local report; no new validation."""
import argparse
import hashlib
import json
import re
from pathlib import Path


def unique(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError('Duplicate JSON key: ' + key)
        result[key] = value
    return result


def resolve(document, pointer):
    if pointer == '':
        return document
    if not pointer.startswith('/'):
        raise ValueError('JSON Pointer must be empty or start with /')
    current = document
    for raw in pointer[1:].split('/'):
        if re.search(r'~(?![01])', raw):
            raise ValueError('Invalid JSON Pointer escape')
        key = raw.replace('~1', '/').replace('~0', '~')
        if isinstance(current, dict):
            if key not in current:
                raise ValueError('Missing pointer: ' + pointer)
            current = current[key]
        elif isinstance(current, list) and re.fullmatch(r'0|[1-9][0-9]*', key):
            if int(key) >= len(current):
                raise ValueError('Array index outside report: ' + pointer)
            current = current[int(key)]
        else:
            raise ValueError('Pointer does not resolve: ' + pointer)
    return current


def view(path, expected_sha256, pointers, max_chars=5000):
    path = Path(path).resolve()
    raw = path.read_bytes()
    digest = hashlib.sha256(raw).hexdigest()
    if digest != expected_sha256:
        raise ValueError('Report SHA-256 mismatch; do not inspect an unbound revision')
    def invalid_constant(value):
        raise ValueError('Invalid JSON number: ' + value)
    document = json.loads(raw, object_pairs_hook=unique, parse_constant=invalid_constant)
    result = {'scope': 'Hash-bound report excerpts; no fresh validation',
              'report': {'path': str(path), 'sha256': digest},
              'sourceStatus': {key: document.get(key) for key in ['overall', 'release', 'targetValidationRequired']} if isinstance(document, dict) else None,
              'values': {pointer: resolve(document, pointer) for pointer in pointers}}
    text = json.dumps(result, ensure_ascii=False, indent=2) + '\n'
    if len(text) > max_chars:
        raise ValueError('View exceeds character limit; request narrower pointers (nothing truncated)')
    return text


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--report', type=Path, required=True)
    parser.add_argument('--sha256', required=True)
    parser.add_argument('--pointer', action='append', required=True)
    parser.add_argument('--max-chars', type=int, default=5000)
    args = parser.parse_args()
    try:
        if not 1 <= args.max_chars <= 16000:
            raise ValueError('max-chars must be between 1 and 16000')
        text = view(args.report, args.sha256, args.pointer, args.max_chars)
    except (ValueError, OSError) as error:
        parser.error(str(error))
    print(text, end='')


if __name__ == '__main__':
    main()
