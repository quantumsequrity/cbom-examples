#!/usr/bin/env python3
"""Opens every line that the tables name, at its source, and counts the numbers of README.md again.

    python3 -I check.py            all tables
    python3 -I check.py --count    only the numbers, without the network

Needs Python 3.9 or newer and nothing else. It reads public files from GitHub, the IETF and the RFC Editor.
"""
import csv, pathlib, re, sys, time, urllib.request
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor

HERE = pathlib.Path(__file__).resolve().parent


def table(name):
    with open(HERE / name, newline='', encoding='utf-8') as f:
        return list(csv.DictReader(f))


def get(url, tries=4):
    for n in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'check.py'}), timeout=40) as r:
                return r.read().decode('utf-8', 'replace')
        except Exception as error:
            last = error
            time.sleep(2 * n + 1)
    raise last


def flat(text):
    return re.sub(r'\s+', ' ', text)


def tls_row(row):
    url = f"https://raw.githubusercontent.com/{row['project']}/{row['commit']}/{urllib.request.quote(row['file'])}"
    lines = get(url).split('\n')
    faults = []
    for number, words in ((row['line'], row['words there']), (row['line that names a recipe'], row['words of that line'])):
        if number and not lines[int(number) - 1].strip().startswith(words):
            faults.append(f"{row['project']} {row['file']}:{number} has other words")
    return faults


def key_row(row):
    url = f"https://raw.githubusercontent.com/{row['project']}/{row['commit']}/{urllib.request.quote(row['file'])}"
    if get(url).split('\n')[int(row['line']) - 1].strip().startswith(row['words there']):
        return []
    return [f"{row['project']} {row['file']}:{row['line']} has other words"]


def document_row(row):
    name = row['document']
    url = f"https://www.rfc-editor.org/rfc/rfc{name[4:]}.txt" if name.startswith('RFC ') else f'https://www.ietf.org/archive/id/{name}.txt'
    text = get(url)
    faults = []
    if row['section'] and not re.search(r'(?m)^ *' + re.escape(row['section']) + r'\.  ', text):
        faults.append(f"{name}: no section {row['section']}")
    if row['words there'] and flat(row['words there']) not in flat(text):
        faults.append(f"{name}: other words")
    return faults


def numbers():
    projects, tls, documents, keys = table('projects.csv'), table('tls.csv'), table('documents.csv'), table('keys.csv')
    own = defaultdict(list)
    for row in tls:
        if row['who decides'] == 'own list':
            own[row['project']].append(row)
    hybrid = {p for p, rows in own.items() if any(r['hybrid with ML-KEM'] == 'yes' for r in rows)}
    go = {r['project'] for r in projects if r['Go program'] == 'yes'}
    recipe = {r['project'] for r in tls if r['line that names a recipe']}
    unasked = [r for r in keys if r['who decides'] in ('fixed', 'default')]
    curves = [r for r in unasked if r['kind'] == 'elliptic curve']
    level = Counter(('RFC' if r['document'].startswith('RFC ') else 'draft', r['level']) for r in documents)
    return [
        ('projects', len(projects)),
        ('with a list of TLS groups of their own', len(own)),
        ('of these with a hybrid', len(hybrid)),
        ('of these without a hybrid', len(own) - len(hybrid)),
        ('without a hybrid, the file names a recipe', len(recipe & (set(own) - hybrid))),
        ('no classical group above 256 bits in any of their lists', sum(all(r['classical group above 256 bits'] == 'no' for r in rows) for rows in own.values())),
        ('Go programs', len(go)),
        ('Go programs without a list of their own', len(go - set(own))),
        ('make signature keys on an elliptic curve', len({r['project'] for r in keys if r['kind'] == 'elliptic curve'})),
        ('make a P-256 signature key without being asked', len({r['project'] for r in curves if r['curve or parameter set'] == 'P-256'})),
        ('at least one of these has no setting', len({r['project'] for r in curves if r['curve or parameter set'] == 'P-256' and r['who decides'] == 'fixed'})),
        ('make a P-384 or P-521 key without being asked', len({r['project'] for r in curves if r['curve or parameter set'] in ('P-384', 'P-521')})),
        ('make ML-DSA keys, some only when asked', len({r['project'] for r in keys if r['kind'] == 'ML-DSA'})),
        ('make an ML-DSA key without being asked', len({r['project'] for r in unasked if r['kind'] == 'ML-DSA'})),
        ('RFCs', sum(n for (kind, _), n in level.items() if kind == 'RFC')),
        ('active drafts', sum(n for (kind, _), n in level.items() if kind == 'draft')),
        ('RFCs whose suites all stop at about 128 bits', level['RFC', '128 only']),
        ('drafts whose suites all stop at about 128 bits', level['draft', '128 only']),
    ]


def main():
    for name, number in numbers():
        print(f'{number:5}  {name}')
    if '--count' in sys.argv:
        return 0
    jobs = [(tls_row, r) for r in table('tls.csv')] + [(key_row, r) for r in table('keys.csv')] + [(document_row, r) for r in table('documents.csv')]
    with ThreadPoolExecutor(8) as pool:
        faults = [f for found in pool.map(lambda job: job[0](job[1]), jobs) for f in found]
    print(f'\n{len(jobs)} rows opened at their source, {len(faults)} with a fault')
    for fault in faults:
        print(' ', fault)
    return 1 if faults else 0


if __name__ == '__main__':
    sys.exit(main())
