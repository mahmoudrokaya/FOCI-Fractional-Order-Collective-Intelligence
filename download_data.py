#!/usr/bin/env python3
"""Acquire exact FOCI source bytes from a user-supplied URL or local file.
No provider URLs are guessed. Default operation lists records only.
"""
import argparse, csv, hashlib, shutil, tempfile
from pathlib import Path
from urllib.parse import urlsplit
from urllib.request import urlopen


def sha(path):
    h = hashlib.sha256()
    with path.open('rb') as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b''):
            h.update(chunk)
    return h.hexdigest()


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--manifest', type=Path, default=Path(__file__).with_name('source_allocation.csv'))
    p.add_argument('--root', type=Path, default=Path(__file__).resolve().parent.parent, help='Experiment root containing Data/')
    p.add_argument('--source-key')
    p.add_argument('--verify-all', action='store_true')
    g = p.add_mutually_exclusive_group()
    g.add_argument('--url', help='Exact provider file URL, not collection homepage')
    g.add_argument('--local-file', type=Path)
    args = p.parse_args()
    with args.manifest.open(encoding='utf-8-sig', newline='') as f:
        rows = list(csv.DictReader(f))
    if len({r['source_key'] for r in rows}) != len(rows):
        p.error('Duplicate source keys')
    data = (args.root / 'Data').resolve()
    def target(r):
        dest = (args.root / r['source_relative_path']).resolve()
        if not dest.is_relative_to(data) or dest == data:
            raise ValueError('Unsafe source path')
        return dest
    if args.verify_all:
        if args.source_key or args.url or args.local_file: p.error('--verify-all is standalone')
        bad = 0
        for r in rows:
            dest = target(r)
            status = 'MISSING' if not dest.is_file() else ('PASS' if sha(dest) == r['source_sha256'] else 'MISMATCH')
            print(status, r['source_key']); bad += status != 'PASS'
        print(f'{len(rows)-bad}/{len(rows)} verified'); return int(bool(bad))
    if not args.source_key:
        if args.url or args.local_file: p.error('Acquisition requires --source-key')
        for r in rows: print(r['source_key'], r['source_relative_path'])
        return 0
    r = next((r for r in rows if r['source_key'] == args.source_key), None)
    if r is None: p.error('Unknown source key')
    dest = target(r)
    if dest.exists():
        if dest.is_file() and sha(dest) == r['source_sha256']:
            print('PASS: existing file', dest); return 0
        p.error('Existing destination differs; move it aside manually')
    if not (args.url or args.local_file):
        print('MISSING:', dest, 'expected SHA-256:', r['source_sha256']); return 1
    if args.url and urlsplit(args.url).scheme != 'https': p.error('HTTPS URL required')
    dest.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=dest.parent, delete=False) as f: tmp = Path(f.name)
    try:
        with tmp.open('wb') as dst:
            if args.url:
                with urlopen(args.url, timeout=60) as src:
                    if urlsplit(src.geturl()).scheme != 'https': raise ValueError('Non-HTTPS redirect')
                    shutil.copyfileobj(src, dst)
            else:
                with args.local_file.open('rb') as src: shutil.copyfileobj(src, dst)
        if sha(tmp) != r['source_sha256']: raise ValueError('SHA-256 mismatch; file rejected')
        if dest.exists(): raise FileExistsError(dest)
        tmp.rename(dest)
        print('PASS:', dest)
    finally:
        tmp.unlink(missing_ok=True)
    return 0

if __name__ == '__main__':
    raise SystemExit(main())
