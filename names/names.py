#!/usr/bin/env python3
"""Every name of an algorithm in CycloneDX lists, with its primitive and its family: in how many lists it stands, and how often.

  python3 -I names/names.py FOLDER OUT

FOLDER holds the lists (*.cbom.json). OUT gets names.csv and names.cdx.json. Needs Python 3.9 or newer and nothing else.
SPDX-License-Identifier: Apache-2.0"""
import collections, csv, json, pathlib, re, sys, uuid

OPEN = 'Unknown (...)'  # All names that begin with "Unknown (" are one row of the table and no name in the list.


def algorithms(parts):
    """(name, primitive, family) of every algorithm of a list, also of one inside another component."""
    for c in parts:
        yield from algorithms(c.get('components', []))
        what = c.get('cryptoProperties', {})
        if what.get('assetType') != 'algorithm': continue
        says = what.get('algorithmProperties', {})
        yield OPEN if c['name'].startswith('Unknown (') else c['name'], says.get('primitive', ''), says.get('algorithmFamily', '')


def main(folder, out):
    lists, entries = collections.Counter(), collections.Counter()
    files = sorted(pathlib.Path(folder).glob('**/*.cbom.json'))
    for file in files:
        rows = collections.Counter(algorithms(json.loads(file.read_text(encoding='utf-8')).get('components', [])))
        lists.update(set(rows)); entries.update(rows)
    # A name of an algorithm has nothing in it that a table or another program could take for something else.
    for row in entries:
        if not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9 .,/()_+-]{0,99}', row[0]): sys.exit('a name that is no name of an algorithm: ' + ascii(row[0]))
    rows = sorted(entries, key=lambda row: (-lists[row], -entries[row], row))
    with open(pathlib.Path(out, 'names.csv'), 'w', newline='', encoding='utf-8') as f:
        table = csv.writer(f, lineterminator='\n')
        table.writerow(('name', 'primitive', 'algorithmFamily', 'lists', 'entries'))
        table.writerows((*row, lists[row], entries[row]) for row in rows)
    parts = []
    for name, primitive, family in rows:
        if name == OPEN: continue
        says = {k: v for k, v in (('primitive', primitive), ('algorithmFamily', family)) if v}
        parts.append({'type': 'cryptographic-asset', 'bom-ref': f'name-{len(parts) + 1}', 'name': name, 'cryptoProperties': {'assetType': 'algorithm', 'algorithmProperties': says}})
    number = uuid.uuid5(uuid.NAMESPACE_URL, json.dumps(parts, sort_keys=True))  # The same names give the same file.
    doc = {'$schema': 'http://cyclonedx.org/schema/bom-1.7.schema.json', 'bomFormat': 'CycloneDX', 'specVersion': '1.7', 'serialNumber': f'urn:uuid:{number}', 'version': 1,
           'metadata': {'component': {'type': 'data', 'bom-ref': 'names', 'name': 'Names of algorithms'}}, 'components': parts}
    pathlib.Path(out, 'names.cdx.json').write_text(json.dumps(doc, indent=1) + '\n', encoding='utf-8')
    print(f'{len(files)} lists, {len(rows)} rows, {len(parts)} names')


if __name__ == '__main__':
    if len(sys.argv) != 3: sys.exit(__doc__)
    main(*sys.argv[1:])
