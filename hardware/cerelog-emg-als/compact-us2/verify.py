"""Check US2 files or compare an offline relink. Standard library only."""

from argparse import ArgumentParser
from hashlib import sha256
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parent


def check_application(path, expected):
    image = path.read_bytes()
    if len(image) != expected['bytes'] or sha256(image).hexdigest() != expected['sha256']:
        raise SystemExit(f'Application mismatch in {path.name}')
    if image[0] != 0xe9 or image[23] != 1 or sha256(image[:-32]).digest() != image[-32:]:
        raise SystemExit('Invalid ESP32 image header or appended digest')
    print(f'Application matches the distributed US2 build ({len(image)} bytes).')


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--application', type=Path, help='Also compare an independently relinked file')
    args = parser.parse_args()
    records = (ROOT / 'SHA256SUMS.txt').read_text(encoding='utf-8').splitlines()
    names = set()
    for record in records:
        digest, name = record.split('  ', 1)
        path = (ROOT / name).resolve()
        if not path.is_relative_to(ROOT) or name in names or not path.is_file():
            raise SystemExit(f'Missing, repeated or invalid entry {name}')
        names.add(name)
        if sha256(path.read_bytes()).hexdigest() != digest:
            raise SystemExit(f'File mismatch in {name}')
    needed = {'VERIFICATION.json', 'us2.py', 'capture.py', 'PROTOCOL.md', 'tests/check.py'}
    if not needed.issubset(names):
        raise SystemExit('Incomplete US2 ledger')
    print(f'{len(names)} listed files verified.')
    meta = json.loads((ROOT / 'VERIFICATION.json').read_text(encoding='utf-8'))
    app = meta['distributed_application']
    if app['path'] in names:
        check_application(ROOT / app['path'], app)
    elif 'PRAYCG_Cerelog_V1_US2.zip' not in names:
        raise SystemExit('No application or distribution kit in the ledger')
    if args.application:
        check_application(args.application, app)


if __name__ == '__main__':
    main()
