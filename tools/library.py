#!/usr/bin/env python3
"""library.py: makes the lists and the pages of this library.

  python3 -I tools/library.py newer          which projects have a version that the library lacks
  python3 -I tools/library.py one harbor     one project from start to end: find the newest version, fetch it, scan it,
                                             leave out what does not belong in a public list, check it, write its page
  python3 -I tools/library.py take FOLDER    take in the lists that "one --out FOLDER" has made, each one checked again
  python3 -I tools/library.py pages          write every page, the front page and INDEX.md again
  python3 -I tools/library.py check          check every list in the library

The projects stand in projects.json, and tools/README.md explains its fields. Needs Python 3.12 or newer and git.

Nothing of a scanned project is ever run. Its tags, its file names and the names in its certificates can hold anything,
so each of them is looked at before it gets into a command, a path or a page, and none of them is ever printed."""
import argparse, collections, concurrent.futures, datetime, hashlib, json, os, pathlib, re, shlex, subprocess, sys, tarfile, tempfile, time, traceback, unicodedata
import urllib.error, urllib.parse, urllib.request

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
LISTS = ROOT / 'lists'
SITE = 'https://github.com/'
TOOL = SITE + 'quantumsequrity/qnsqy-cbom'
MEGABYTE = 1024 * 1024

# What a word may look like before it gets into a command, a path or an address.
KEY = re.compile(r'[a-z0-9][a-z0-9-]{0,39}')
REPO = re.compile(r'[A-Za-z0-9][A-Za-z0-9-]{0,38}/[A-Za-z0-9][A-Za-z0-9_.-]{0,99}')
WORD = re.compile(r'[A-Za-z0-9][A-Za-z0-9._+-]{0,99}')
TAG = re.compile(r'[A-Za-z0-9][A-Za-z0-9._+-]{0,99}(/[A-Za-z0-9][A-Za-z0-9._+-]{0,99}){0,3}')
FOLDER = re.compile(r'[A-Za-z0-9][A-Za-z0-9._-]{0,99}(/[A-Za-z0-9][A-Za-z0-9._-]{0,99}){0,9}')
IMAGE = re.compile(r'[a-z0-9][a-z0-9.-]{0,99}(/[a-z0-9][a-z0-9._-]{0,99}){1,5}:[A-Za-z0-9][A-Za-z0-9._-]{0,99}')
COMMIT = re.compile(r'[0-9a-f]{40}')
SHA256 = re.compile(r'[0-9a-f]{64}')
DATE = re.compile(r'20[0-9]{2}-[01][0-9]-[0-3][0-9]')
VERSION = r'[0-9]{1,9}(\.[0-9]{1,9}){0,4}'

FIELDS = {'key', 'name', 'about', 'what', 'repo', 'find', 'tag', 'version', 'branch', 'folder', 'package', 'unpack', 'images', 'deep', 'ignore', 'without', 'keep'}
IMAGE_FIELDS = {'key', 'name', 'image', 'repo', 'tag', 'version'}
FACTS = {'version', 'repo', 'tag', 'branch', 'commit', 'date', 'made', 'tool', 'folder', 'package', 'unpack', 'images', 'sha256', 'deep', 'ignore', 'tests'}
IMAGE_FACTS = {'key', 'name', 'version', 'image', 'sha256', 'date'}

# What the tables of a page leave out: the words of the page, and the places that they stand for. A place is known by a whole word
# in the name of a folder (tests/, reg-tests/, sample-app/) or by a clear beginning or ending of a file (test_a.py, a_test.go).
# Any other word in the name of a file says nothing: ssl_sample.c and proof.go are code. Rather too narrow than too broad: a test
# that is shown can be seen, and gets a pattern of its own in projects.json, but nobody notices code that is missing.
def folder(words): return rf'(?:^|/)(?:[^/]*[_.-])?(?:{words})(?:[_.-][^/]*)?/'


CODE = 'go|rs|py|[cm]?[jt]sx?|rb|lua|c|cc|cpp|h|hpp|sh|pl|ex|exs|swift|dart'
ASIDE = {
    'tests': folder(r'(?<!self[_-])tests?|testing|testdata|testsuites?|testutils?|fixtures?|mocks?|e2e|fuzz|fuzzing') + r'|(?:^|/)spec/|(?:^|/)tests?(?:[_.-][^/]*)?$|(?<!self)[_.-]tests?\.(?:' + CODE + ')$'
             r'|\.spec\.[cm]?[jt]sx?$|(?-i:[A-Za-z0-9]Tests?)\.(?:java|kt|cs)$|(?:^|/)(?:conftest\.py|testing\.go|\.env\.test)$',
    'benchmarks': r'(?:^|/)benches/',
    'examples': folder('examples?|samples?') + r'|(?:^|/)example\.\w+$|(?:^|/)\.env\.(?:example|sample)$',
    'documentation': r'(?:^|/)(?:docs?|documentation)/|\.(?:md|mdx|rst|adoc|pod)$',
    '`scripts`': r'(?:^|/)scripts/',
    '`.github`': r'(?:^|/)\.github/',
}
# A project can have words of its own for more of it: plain ones, or the name of a folder between two backticks.
WORDS = re.compile(r'(?=.{1,60}$)(?:[A-Za-z]+(?: [A-Za-z]+)*(?: \(`[\w./-]+`\))?|`[\w./-]+`)')

# A branch moves every day. A new list of it after this many days is enough.
BRANCH_DAYS = 30


class Stop(Exception):
    """Why a project is left out, always in our own words: the log of the nightly run is public."""


def fit(pattern, word, what):
    """The word itself, when it has the form that is allowed."""
    if not isinstance(word, str) or not pattern.fullmatch(word) or '..' in word:
        raise Stop(f'{what} has a form that is not allowed')
    return word


def load():
    """The table of projects, checked."""
    table = json.loads((HERE / 'projects.json').read_text(encoding='utf-8'))
    fit(WORD, table['tool']['version'], 'the version of the program')
    fit(SHA256, table['tool']['archive'], 'the SHA-256 of the archive')
    fit(SHA256, table['tool']['program'], 'the SHA-256 of the program')
    seen = set()
    for p in table['projects']:
        key = fit(KEY, p.get('key'), 'a key')
        if key in seen: raise Stop(f'{key}: this key stands in the table twice')
        seen.add(key)
        if set(p) - FIELDS: raise Stop(f'{key}: a field that is not known')
        fit(REPO, p.get('repo'), key + ': repo')
        if p.get('find') == 'branch': fit(WORD, p.get('branch'), key + ': branch')
        elif p.get('find') not in ('release', 'tag'): raise Stop(f'{key}: find is release, tag or branch')
        elif p.get('tag', '').count('{version}') != 1: raise Stop(f'{key}: tag holds {{version}} once')
        if sum(k in p for k in ('folder', 'package', 'images')) > 1: raise Stop(f'{key}: only one of folder, package and images')
        if p.get('find') == 'branch' and ('package' in p or 'images' in p): raise Stop(f'{key}: a package or an image has a version')
        if 'unpack' in p and 'package' not in p: raise Stop(f'{key}: only a package is unpacked')
        for i in p.get('images', []):
            fit(KEY, i.get('key'), key + ': the key of an image')
            if set(i) - IMAGE_FIELDS or not i.get('name') or ('repo' in i) != ('tag' in i): raise Stop(f'{key}: an image with a field that is not known, or that lacks one')
        if len({i['key'] for i in p.get('images', [])}) != len(p.get('images', [])): raise Stop(f'{key}: two images with the same key')
        if 'folder' in p: fit(FOLDER, p['folder'], key + ': folder')
        re.compile(p.get('version', VERSION))
        if 'without' in p and not (isinstance(p['without'], dict) and p['without']): raise Stop(f'{key}: without has words and a pattern for each')
        for words in p.get('without', {}): fit(WORDS, words, key + ': the words for what the page leaves out')
        for pattern in (*p.get('without', {}).values(), *(p[k] for k in ('keep',) if k in p)):
            try: everything = re.search(pattern, '')
            except (re.error, TypeError): raise Stop(f'{key}: a pattern that is none') from None
            if everything: raise Stop(f'{key}: a pattern that fits every place')
    return table


def aside_of(p):
    """What the page of a project leaves out, as (words, pattern) in the order in which a place is looked at, and the pattern of what is its code all the same.
    The words of the project itself say most, so they come first."""
    own, keep = p.get('without', {}), p.get('keep')
    order = dict.fromkeys([*(words for words in own if words not in ASIDE), '`.github`', *ASIDE])
    return [(words, re.compile('|'.join(filter(None, (ASIDE.get(words), own.get(words)))), re.I)) for words in order], re.compile(keep, re.I) if keep else None


def project(table, key):
    for p in table['projects']:
        if p['key'] == key: return p
    raise Stop('there is no project with this key in projects.json')


def address(repo): return SITE + repo


# ---------------------------------------------------------------- getting things

def clean_env(home, **more):
    """The surroundings of a program that we start: no settings, no sign-in and no secret of the caller."""
    return {'PATH': '/usr/local/bin:/usr/bin:/bin', 'HOME': str(home), 'LC_ALL': 'C.UTF-8', **more}


def git(*args, cwd=None, seconds=900):
    """Git without settings, hooks, large files (LFS) or questions. What it says is not shown."""
    with tempfile.TemporaryDirectory() as home:
        env = clean_env(home, GIT_TERMINAL_PROMPT='0', GIT_CONFIG_NOSYSTEM='1', GIT_CONFIG_GLOBAL='/dev/null', GIT_ALLOW_PROTOCOL='https', GIT_LFS_SKIP_SMUDGE='1')
        try: r = subprocess.run(['git', '-c', 'core.hooksPath=/dev/null', *args], cwd=cwd, env=env, stdin=subprocess.DEVNULL, capture_output=True, timeout=seconds)
        except subprocess.TimeoutExpired: raise Stop(f'git {args[0]} took more than {seconds} seconds')
    if r.returncode: raise Stop(f'git {args[0]} ended with {r.returncode}')
    return r.stdout.decode('utf-8', 'replace')


def ask(url, **headers):
    """An answer of a web server. A connection that breaks is tried three times."""
    for wait in (3, 15, None):
        try: return urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'cbom-examples', **headers}), timeout=30)
        except OSError as e:
            if isinstance(e, urllib.error.HTTPError): e.close()
            if wait is None or getattr(e, 'code', 500) < 500: raise Stop(f'the server did not give what was asked for ({getattr(e, "code", type(e).__name__)})')
        time.sleep(wait)


def api(path):
    """An answer of GitHub's API. A token in GH_TOKEN allows more questions in an hour; it is not needed."""
    token = os.environ.get('GH_TOKEN')
    with ask('https://api.github.com/' + path, Accept='application/vnd.github+json', **({'Authorization': 'Bearer ' + token} if token else {})) as r:
        return json.load(r)


def download(url, to, most):
    """Loads a file and gives its SHA-256."""
    h, size = hashlib.sha256(), 0
    with ask(url) as r, open(to, 'wb') as f:
        while part := r.read(MEGABYTE):
            size += len(part)
            if size > most: raise Stop(f'a file of more than {most // MEGABYTE} MB')
            h.update(part); f.write(part)
    return h.hexdigest()


def released_program(tool, folder):
    """The released program for Linux on x86-64, checked against the two SHA-256 in projects.json."""
    if sys.platform != 'linux' or os.uname().machine != 'x86_64': raise Stop('on this system: name the program with --tool')
    name = f"qnsqy-cbom-{tool['version']}-linux-x86_64"
    archive, program = folder / 'archive.tar.gz', folder / 'qnsqy-cbom'
    if download(f"{TOOL}/releases/download/v{tool['version']}/{name}.tar.gz", archive, 100 * MEGABYTE) != tool['archive']:
        raise Stop('the archive of the program is not the one that projects.json names')
    with tarfile.open(archive) as t: data = t.extractfile(f'{name}/qnsqy-cbom').read()
    if hashlib.sha256(data).hexdigest() != tool['program']: raise Stop('the program is not the one that projects.json names')
    program.write_bytes(data); program.chmod(0o755)
    return program


# ---------------------------------------------------------------- which version

def number(version): return [int(x) for x in re.findall('[0-9]+', version)]


def version_of(p, tag):
    """The version that a tag of this project stands for, with dots also where the tag has "_". None when the tag is of another kind."""
    before, after = p['tag'].split('{version}')
    if not isinstance(tag, str) or not TAG.fullmatch(tag) or '..' in tag: return None
    if not tag.startswith(before) or not tag.endswith(after) or len(tag) <= len(before) + len(after): return None
    version = tag[len(before):len(tag) - len(after)]
    return version.replace('_', '.') if re.fullmatch(p.get('version', VERSION), version) and WORD.fullmatch(version) else None


def newest(p):
    """The newest version of a project and where it is: a tag, or the commit of a branch."""
    if p['find'] == 'branch':
        commit = fit(COMMIT, git('ls-remote', '--', address(p['repo']), 'refs/heads/' + p['branch']).split('\t')[0], 'the commit')
        return f"{p['branch']}-{commit[:7]}", commit
    if p['find'] == 'release':
        tags = [r['tag_name'] for r in api(f"repos/{p['repo']}/releases?per_page=100") if not r['draft'] and not r['prerelease']]
    else:
        tags = [row.split('\t')[1].removeprefix('refs/tags/') for row in git('ls-remote', '--tags', '--refs', '--', address(p['repo'])).splitlines() if '\t' in row]
    found = {version_of(p, t): t for t in tags}
    found.pop(None, None)
    if not found: raise Stop('no ' + p['find'] + ' that fits the table')
    best = max(found, key=number)
    return best, found[best]


def lists(key, root=LISTS):
    """What the library has of a project: folder and facts of each list, the newest first."""
    have = []
    for f in sorted((root / key).glob('*/source.json')): have.append((f.parent, json.loads(f.read_text(encoding='utf-8'))))
    tags = sorted((x for x in have if 'tag' in x[1]), key=lambda x: number(x[1]['version']), reverse=True)
    branches = sorted((x for x in have if 'tag' not in x[1]), key=lambda x: x[1]['date'], reverse=True)
    late = branches and (not tags or branches[0][1]['date'] > tags[0][1]['date'])
    return branches[:1] + tags + branches[1:] if late else tags + branches


def lacking(p, tool, today):
    """The newest version, when the library has no list of it or one that another version of the program made. Else None."""
    version, ref = newest(p)
    have = [facts for _, facts in lists(p['key'])]
    for facts in have:
        if facts['version'] == version: return None if facts['tool'] == tool['version'] else (version, ref)
    if p['find'] == 'branch':
        made = [datetime.date.fromisoformat(f['made']) for f in have if 'branch' in f]
        if made and (today - max(made)).days < BRANCH_DAYS: return None
    elif any(number(f['version']) > number(version) for f in have if 'tag' in f): return None
    return version, ref


def outdated(p, tool, but=None):
    """Tag or commit of each list that another version of the program made, without the one that is made again anyway."""
    refs = [facts['tag'] if 'tag' in facts else facts['commit'] for _, facts in lists(p['key']) if facts['tool'] != tool['version']]
    return [ref for ref in refs if ref != but]


def of_branch(p, ref):
    """The project as it was for a list of a branch that stands beside the lists of its releases."""
    if ref is None or p['find'] == 'branch' or not COMMIT.fullmatch(ref): return p
    branch = next((facts['branch'] for _, facts in lists(p['key']) if 'branch' in facts and facts['commit'] == ref), None)
    return {**p, 'find': 'branch', 'branch': branch} if branch else p


# ---------------------------------------------------------------- fetch and scan

def fetch(p, version, ref, work):
    """Puts one version into WORK. Gives the folder to stand in, what to scan there, and the facts for its page."""
    facts = {'version': version, 'repo': p['repo']}
    if p['find'] == 'branch': facts['branch'] = p['branch']
    else: facts['tag'] = ref
    for k in ('deep', 'ignore'):
        if p.get(k): facts[k] = p[k]
    if 'package' in p:
        name = fit(WORD, p['package'].replace('{version}', version), 'the name of the package')
        release = api(f"repos/{p['repo']}/releases/tags/{ref}")
        digest = download(f"{address(p['repo'])}/releases/download/{ref}/{name}", work / name, 2000 * MEGABYTE)
        said = {a['name']: a.get('digest') for a in release['assets']}.get(name)
        if said and said != 'sha256:' + digest: raise Stop('the package is not the one that the release names')
        facts |= {'package': name, 'sha256': digest, 'date': fit(DATE, release['published_at'][:10], 'the date')}
        if not p.get('unpack'): return work, name, facts
        unpack(work / name, work / 'unpacked' / p['key'])
        return work / 'unpacked', p['key'], {**facts, 'unpack': True}
    name = p['repo'].split('/')[1]
    at = work / name
    git('init', '-q', '--', str(at))
    git('remote', 'add', 'origin', address(p['repo']), cwd=at)
    for wait in (3, 15, None):
        try: git('fetch', '-q', '--depth', '1', '--no-tags', '--no-recurse-submodules', 'origin', ref if p['find'] == 'branch' else 'refs/tags/' + ref, cwd=at); break
        except Stop:
            if wait is None: raise
        time.sleep(wait)
    git('checkout', '-q', *(['-B', p['branch']] if p['find'] == 'branch' else ['--detach']), 'FETCH_HEAD', cwd=at)
    commit = fit(COMMIT, git('rev-parse', 'HEAD', cwd=at).strip(), 'the commit')
    if p['find'] == 'branch' and commit != ref: raise Stop('the branch gave another commit than the one asked for')
    when = datetime.datetime.fromisoformat(git('show', '-s', '--format=%cI', 'HEAD', cwd=at).strip()).astimezone(datetime.timezone.utc)
    facts |= {'commit': commit, 'date': when.date().isoformat()}
    if 'folder' not in p: return work, name, facts
    if not (at / p['folder']).is_dir() or not (at / p['folder']).resolve().is_relative_to(at.resolve()): raise Stop('the folder to scan is not there')
    return at, p['folder'], {**facts, 'folder': p['folder']}


def unpack(archive, to, most=8000 * MEGABYTE):
    """Unpacks a tar archive. Nothing gets out of the folder TO: no path, no link and no device of it."""
    to.mkdir(parents=True)
    with tarfile.open(archive) as tar:
        for n, member in enumerate(tar):
            most -= member.size
            if n >= 100_000 or most < 0: raise Stop('the package holds too much')
            try: tar.extract(member, to, filter='data')
            except tarfile.FilterError: raise Stop('a file of the package would get out of its folder')


def fetch_image(i, version, work):
    """Loads an image for Linux on x86-64 as KEY.tar into WORK. Gives its facts."""
    if 'repo' in i: version, _ = newest({**i, 'find': 'release'})
    image = fit(IMAGE, i['image'].replace('{version}', version), 'the name of the image')
    raw = command('skopeo', 'inspect', '--raw', 'docker://' + image)
    said = json.loads(raw)
    if 'manifests' in said: digests = [m['digest'] for m in said['manifests'] if m.get('platform', {}).get('os') == 'linux' and m['platform'].get('architecture') == 'amd64']
    else: digests = ['sha256:' + hashlib.sha256(raw).hexdigest()]
    if not digests: raise Stop('there is no image for Linux on x86-64')
    digest = fit(SHA256, digests[0].removeprefix('sha256:'), 'the digest of the image')
    at = f"docker://{image.rsplit(':', 1)[0]}@sha256:{digest}"
    made = json.loads(command('skopeo', 'inspect', '--config', at))
    if (made['os'], made['architecture']) != ('linux', 'amd64'): raise Stop('the image is not for Linux on x86-64')
    command('skopeo', 'copy', '--quiet', '--retry-times', '3', at, f"docker-archive:{work / i['key']}.tar:{image}")
    return {'key': i['key'], 'name': i['name'], 'version': version, 'image': image, 'sha256': digest, 'date': fit(DATE, made['created'][:10], 'the date')}


def command(*args, seconds=1800):
    """Another program whose answer we read. What it says to the screen is not shown."""
    with tempfile.TemporaryDirectory() as home:
        try: r = subprocess.run(args, env=clean_env(home, XDG_RUNTIME_DIR=home), stdin=subprocess.DEVNULL, capture_output=True, timeout=seconds)
        except FileNotFoundError: raise Stop(f'{args[0]} is needed for this project')
        except subprocess.TimeoutExpired: raise Stop(f'{args[0]} took more than {seconds} seconds')
    if r.returncode:
        if TRACE: print(r.stderr.decode('utf-8', 'replace')[-2000:], file=sys.stderr)
        raise Stop(f'{pathlib.Path(args[0]).name} ended with {r.returncode}')
    return r.stdout


def options(facts):
    return (['--deep'] if facts.get('deep') else []) + [x for pattern in facts.get('ignore', []) for x in ('--ignore', pattern)]


def scan(name, version, facts, at, target, work, program):
    """The list as the program writes it. It holds findings and places of private keys: it stays in WORK, like all that the program says."""
    raw, home = work / 'raw.cbom.json', work / 'home'
    home.mkdir(exist_ok=True)
    args = [str(program), 'scan', target, *options(facts), '--target-name', name, '--target-version', version, '--output', str(raw), '--force']
    with open(work / 'screen.txt', 'wb') as screen:
        try: r = subprocess.run(args, cwd=at, env=clean_env(home), stdin=subprocess.DEVNULL, stdout=screen, stderr=screen, timeout=2400)
        except subprocess.TimeoutExpired: raise Stop('the scan took more than 40 minutes')
    if r.returncode: raise Stop(f'the scan ended with {r.returncode}')
    return json.loads(raw.read_text(encoding='utf-8'))


# ---------------------------------------------------------------- what stays out of a public list

def kind(c): return c['type'] if c['type'] != 'cryptographic-asset' else c['cryptoProperties']['assetType']


def private(c):
    """Keys, keystores, signatures, password hashes, and a check or a signature that is switched off."""
    if kind(c) == 'related-crypto-material': return not re.search(r'public key', c['name'], re.I)
    return bool(re.search(r'switched off|^JWT without a signature$|^Unknown \(.*\b(private key|keystore|signature)\b.* not read\)$', c['name'], re.I))


def spots(c): return c.get('evidence', {}).get('occurrences', [])


def walk(x):
    """Every object and every text in a list, from the outside to the inside."""
    yield x
    if isinstance(x, (dict, list)):
        for v in x.values() if isinstance(x, dict) else x: yield from walk(v)


def objects(x): return [v for v in walk(x) if isinstance(v, dict)]


SECRET = re.compile(r'private|secret|password|kerberos keys|TSIG key', re.I)

# A public list names, it does not judge. RATES are the remarks with which the program says how good an algorithm, a setting or a library is, or by which rule:
# they go. NAMES are the remarks that say what stands in a file. A remark in neither of the two goes as well, and the log names it: a new version of the
# program can bring new ones, and somebody has to look at them first.
RATES = re.compile(r'finding|protocol\.(?:weakVersion|noEncryption)|nist[-.].+|fips(?:\..+)?|library\.(?:notMaintained|support)(?:\..+)?|tls\.permits\..+|tls\.switch\..+|tls\.setting\.notInEffect|'
                   r'tls\.cipherList\.selectNothing|database\..+|jose\.unsecured|ats(?:\..+)?|java\.tls\.notDisabled|key\.curve\.form|signature\.pss\.note|passwordHash\.lowestCost|dnssec\.registry\..+|'
                   r'kerberos\.linesRefused')
NAMES = re.compile(r'aws\.securityPolicy(?:\.content)?|basis|dnssec\.(?:algorithm|digestType|mnemonic|role|validation|nsec3\.\w+)|embedded\.outerLine|encryption|evidence|file\.(?:encoding|sizeBytes)|found\.by|'
                   r'gnutls\.takenAway|hash\.chosenAtRunTime|java\.tls\.disabledAlgorithms|jwk\.(?:alg|kid|use)|kerberos\.(?:enctypes|setting\.\w+)|key\.(?:publicExponent|size|state\.reason|usedForConfidentiality)|'
                   r'keyBits|kind|library(?:\.(?:fileNumber|sha256))?|managed|occurrences\.total|openpgp\.(?:expires|fingerprint|keyFlags|keyId|keyVersion|primaryFingerprint|role|selfSignature\w+|policy\.\w+)|'
                   r'openssl\.(?:defaultProperties|legacyProvider)|openvpn\.(?:dataCiphers|mode)|package\.(?:askedFor|fromElsewhere|name|purl|registry)|part\.of|parts|passwordHash\.scheme|placeholder\.reason|'
                   r'policy\.mode|postgresql\.(?:entries|method)|protection\.kdf\.iterations|protocol\.name|quantum|read(?:\.reason)?|scan\..+|seenIn|signature\.pss\.(?:maskFunction|saltLength)|ssh\.[A-Z]\w*(?:\.change)?|'
                   r'ssh\.(?:certificate(?:\.validBeforeUnix)?|context|fingerprint|include|keyExchange\.default|keyType|securityKey|side)|subgroup\.sizeBits|tagBits|tls\.setting\.[A-Za-z_-]+|'
                   r'tls\.(?:certificateFile|cipherList(?:\.(?:excluded|securityLevel|selectors))?|cipherSuites(?:13|\.(?:notRecognised|note|source))?|context|filesNotLinked|groups(?:\.(?:notRecognised|note))?|'
                   r'keyExchange\.default|keyFile|maxVersion|passedOn|priority|product|signatureSchemes(?:\.note)?|versions(?:\.(?:basis|notRecognised|note|off))?)|x509\.\w+')
NOT_SORTED = collections.Counter()
# The program writes this behind the number of a public exponent.
JUDGED = re.compile(r'(public exponent: \d+), which FIPS 186-5 does not allow for a new key')


def rates(q):
    """Whether a remark judges, or is one that nobody has sorted yet."""
    ours, name = q.get('name', '').startswith('qnsqy-cbom:'), q.get('name', '').removeprefix('qnsqy-cbom:')
    if not ours: return False
    if RATES.fullmatch(name) or (name, q.get('value')) == ('quantum', 'vulnerable'): return True
    if name in ('encryption', 'dnssec.validation') and re.search(r'^off\b|\bnone\b', str(q.get('value'))): return True
    if NAMES.fullmatch(name): return False
    NOT_SORTED[name] += 1
    return True


def clean(doc):
    """The list without private keys, unread keys and keystores, signatures, password hashes and switched-off checks, and without all that judges."""
    out = [c for c in doc['components'] if private(c)]
    gone = {c['bom-ref'] for c in out}
    # Another entry does not tell the place of a private key or a password, and neither do the notes on files that were not read whole.
    hidden = {(o['location'], o.get('line')) for c in out if SECRET.search(c['name']) for o in spots(c)}
    files = {o['location'] for c in out if SECRET.search(c['name']) or re.search('keystore', c['name'], re.I) for o in spots(c)}
    kept, bare = [], {}
    for c in doc['components']:
        if c['bom-ref'] in gone: continue
        if spots(c) and hidden:
            rest = [o for o in spots(c) if (o['location'], o.get('line')) not in hidden]
            if not rest: bare[c['bom-ref']] = c; continue
            c['evidence']['occurrences'] = rest
        kept.append(c)
    # An algorithm that has lost all its places stays when another entry names it, as a public key does.
    for ref in {x for c in kept for x in walk(c) if isinstance(x, str) and x in bare}:
        if kind(bare[ref]) == 'algorithm': del bare.pop(ref)['evidence']['occurrences']
    gone |= set(bare)
    doc['components'] = [c for c in doc['components'] if c['bom-ref'] not in gone]
    # What other entries say of those that are left out.
    def names(e): return e in gone if isinstance(e, str) else isinstance(e, dict) and (e.get('ref') in gone or isinstance(e.get('value'), str) and e['value'] in gone)
    for x in objects(doc['components']):
        for k, v in list(x.items()):
            if isinstance(v, str) and v in gone: del x[k]
            elif isinstance(v, list) and any(map(names, v)):
                x[k] = [e for e in v if not names(e)]
                if not x[k]: del x[k]
    if 'dependencies' in doc:
        doc['dependencies'] = [e for e in doc['dependencies'] if e['ref'] not in gone]
        for e in doc['dependencies']:
            for k in ('dependsOn', 'provides'):
                if k in e:
                    e[k] = [r for r in e[k] if r not in gone]
                    if not e[k]: del e[k]
    for k in ('vulnerabilities', 'annotations', 'compositions'): doc.pop(k, None)
    def says(q):
        if rates(q): return True
        return q.get('name') in ('qnsqy-cbom:scan.partlyReadPath', 'qnsqy-cbom:scan.notUnderstoodPath') and any(q['value'] == f or q['value'].startswith(f + ':') for f in files)
    for x in objects(doc):
        if isinstance(x.get('properties'), list):
            x['properties'] = [q for q in x['properties'] if not says(q)]
            if not x['properties']: del x['properties']
        if isinstance(x.get('additionalContext'), str): x['additionalContext'] = JUDGED.sub(r'\1', x['additionalContext'])
    if any(isinstance(x, str) and x in gone for x in walk(doc)): raise Stop('an entry that was left out is still named in the list')
    leave_out_addresses(doc)
    return doc


# The mail address or the name of a person can stand in a certificate. Nobody needs them to read a list of cryptography.
# MAIL is a field made for one, whatever stands in it, because a name can be cut before its "@". ADDRESS is every other one, with the name of its
# owner behind it when it stands there: joe@laptop (Joe Smith). No address is "localhost@1496330654", a host and a time as Kubernetes writes them,
# and neither is "release.yml@refs/heads/main", a workflow on GitHub. Each pattern takes one look at a character, however long a name is.
# PERSON is a field made for a first or last name, which OpenSSL calls GN and SN.
LEFT_OUT = '(left out)'
VALUE = r'\s*+((?:[^,/+;]|[,/+;](?!\s*+[\w.-]++\s*+[=:]))++)'
MAIL = re.compile(r'(?<![^\s,/+;])((?:(?:OID\.)?(?:1\.2\.840\.113549\.1\.9\.1|0\.9\.2342\.19200300\.100\.1\.3)|E|E-?mail|EmailAddress|Mail|RFC822Mailbox)\s*+=|(?:E-?mail|RFC822(?: ?Name)?)\s*+:)' + VALUE, re.I)
ADDRESS = re.compile(r'(?<![^\s,;:=<>()"/\\])(?:"[^"]*+"|[^\s,;:=<>()"/\\]+)(?:[@\uff20\ufe6b]|%40)(?!\d++(?![^\s,;:=<>()"/\\])|refs/|[0-9a-f]{40}(?![^\s,;:=<>()"/\\]))[^\s,;:=<>()"/\\]*+(?: \([^()]*+\))?', re.I)
PERSON = re.compile(r'(?<![^\s,/+;])((?:(?:OID\.)?2\.5\.4\.42?|surname|givenName|SN|GN)\s*+=)' + VALUE, re.I)
# An algorithm of SSH has a name of the same form: hmac-sha2-256-etm@openssh.com.
SSH_NAME = re.compile(r'[a-z0-9.-]+@(?:openssh\.com|libssh\.org)')


def without_address(text, found=None, ssh=False):
    """The text with "(left out)" in the place of each mail address and of the name of a person. The addresses go into FOUND. With SSH, its names of algorithms stay."""
    def out(what):
        if ssh and SSH_NAME.fullmatch(what): return what
        if found is not None: found.add(what)
        return LEFT_OUT
    text = ADDRESS.sub(lambda m: out(m[0]), MAIL.sub(lambda m: m[1] + out(m[2]), text))
    names = {m[2].strip() for m in PERSON.finditer(text)}
    if not names: return text
    text = PERSON.sub(lambda m: m[1] + LEFT_OUT, text)
    # The common name often says it once more: CN=Joe Smith, surname=Smith, givenName=Joe. More than a few names are no person.
    return text if len(names) > 9 else re.sub(rf"{re.escape(LEFT_OUT)}|(?<!\w)(?:{'|'.join(re.escape(x) for x in sorted(names, key=len, reverse=True))})(?!\w)", LEFT_OUT, text, flags=re.I)


def mapped(x, f, but):
    """X with F applied to every text in it. What stands under a key of BUT stays, and so does a note on a path."""
    if isinstance(x, str): return f(x)
    if isinstance(x, list): return [mapped(v, f, but) for v in x]
    if not isinstance(x, dict) or x.get('name') in ('qnsqy-cbom:scan.notUnderstoodPath', 'qnsqy-cbom:scan.partlyReadPath'): return x
    return {k: v if k in but else mapped(v, f, but) for k, v in x.items()}


def without_addresses(c, found=None, refs=()):
    """A certificate or a public key without the mail addresses and names of people in its texts. Paths and references stay."""
    if kind(c) not in ('certificate', 'related-crypto-material'): return c
    return mapped(c, lambda s: s if s in refs else without_address(s, found, kind(c) != 'certificate'), ('location',))


def leave_out_addresses(doc):
    """Takes the mail addresses out of certificates and keys, and out of each other text of the list in which one of them stands."""
    found, refs = set(), {c['bom-ref'] for c in doc['components']}
    doc['components'] = [without_addresses(c, found, refs) for c in doc['components']]
    found = sorted((re.escape(a) for a in found if ADDRESS.search(a)), key=len, reverse=True)
    if not found: return
    same = re.compile(rf"(?<![\w.+@-])(?:{'|'.join(found)})(?![\w@-])")
    # An entry keeps a reference of its own, also when two differ only in the address.
    new = {}
    for ref in sorted(refs):
        if (to := same.sub(LEFT_OUT, ref)) != ref:
            new[ref] = next(x for n in range(1, len(refs) + 2) if (x := to + (f'-{n}' if n > 1 else '')) not in refs and x not in new.values())
    for k, v in doc.items(): doc[k] = mapped(v, lambda s: new.get(s) or same.sub(LEFT_OUT, s), ('location', 'purl'))


LEFT = re.compile(r'PRIVATE KEY|-----BEGIN|keystore format|SIGNATURE not read|\$2[aby]\$|\$[156]\$|"vulnerabilities"|"annotations"|:finding"|weakVersion"')


def files(p, facts):
    """The lists of one version: its key, and the name and version that stand in it. A project with images has one for each."""
    return [(i['key'], i['name'], i['version']) for i in facts['images']] if 'images' in facts else [(p['key'], p['name'], facts['version'])]


def look(text, name, version, facts, tool):
    """Stops a list in which something is left that does not belong in public, or that is not what it says. Gives the list."""
    if LEFT.search(text): raise Stop('something is left in the list that does not belong in public')
    doc = json.loads(text)
    if any(private(c) for c in doc['components']): raise Stop('a private entry is left in the list')
    if any(rates(q) for x in objects(doc) for q in x.get('properties') or []) or JUDGED.search(text): raise Stop('a remark that judges is left in the list')
    if not doc['components']: raise Stop('the list is empty')
    if any(without_addresses(c) != c for c in doc['components']): raise Stop('a mail address or the name of a person is left in the list')
    made, what = doc['metadata']['tools']['components'][0], doc['metadata']['component']
    if doc.get('bomFormat') != 'CycloneDX' or (made['name'], made['version'], made['hashes'][0]['content']) != ('qnsqy-cbom', facts['tool'], tool['program'] if facts['tool'] == tool['version'] else made['hashes'][0]['content']):
        raise Stop('the list was not made by the released program')
    if (what['name'], what['version']) != (name, version): raise Stop('the list is of another project or version')
    # In a source this is a large archive among the tests. A package or an image has to be there as a whole.
    if 'commit' not in facts and any((q['name'], q['value']) == ('qnsqy-cbom:scan.limitReached', 'archive-bytes') for q in doc['metadata'].get('properties', [])):
        raise Stop('an archive in it is larger than the limit for one')
    return doc


def look_facts(p, facts, folder):
    """Stops facts that do not have their form: a page is made from them."""
    if set(facts) - FACTS or ('tag' in facts) == ('branch' in facts): raise Stop('the facts have a field that is not known, or lack one')
    if fit(WORD, facts['version'], 'the version') != folder: raise Stop('the folder has another name than the version')
    fit(REPO, facts['repo'], 'the repository'); fit(WORD, facts['tool'], 'the version of the program')
    fit(TAG, facts.get('tag', facts.get('branch')), 'the tag'); fit(DATE, facts['made'], 'the day')
    for k, pattern in (('commit', COMMIT), ('sha256', SHA256), ('package', WORD), ('folder', FOLDER), ('date', DATE)):
        if k in facts: fit(pattern, facts[k], k)
    if sum(k in facts for k in ('commit', 'sha256', 'images')) != 1 or ('images' in facts) == ('date' in facts): raise Stop('the facts name no commit, no SHA-256 and no image')
    named = {(i['key'], i['name']) for i in p.get('images', [])}
    for i in facts.get('images', []):
        if set(i) != IMAGE_FACTS or (i['key'], i['name']) not in named: raise Stop('the facts name an image that is not in the table')
        fit(WORD, i['version'], 'the version'); fit(IMAGE, i['image'], 'the image'); fit(SHA256, i['sha256'], 'the digest'); fit(DATE, i['date'], 'the date')
    if len({i['key'] for i in facts.get('images', [])}) != len(facts.get('images', [])): raise Stop('the facts name an image twice')
    if not all(isinstance(n, int) for blocks in facts.get('tests', {}).values() for first, last in blocks for n in (first, last)): raise Stop('the places of the tests are not numbers')


def tests_within(root, doc):
    """Rust and Erlang keep tests in the source file itself. Gives path -> [[first line, last line], ...]."""
    found = {}
    for path in sorted({o['location'] for c in doc['components'] for o in spots(c)}):
        if not path.endswith(('.rs', '.erl')) or '!/' in path or '..' in path.split('/'): continue
        f = root / path
        if not f.is_file() or not f.resolve().is_relative_to(root.resolve()): continue
        rows = f.read_text(encoding='utf-8', errors='replace').split('\n')
        blocks = (rust_tests if path.endswith('.rs') else erlang_tests)(rows)
        if blocks: found[path] = blocks
    return found


def only_for_tests(row):
    """Whether a line of Rust says that what follows is built for tests alone: cfg(test), or cfg(all(test, ...))."""
    m = re.match(r'#\[cfg\((?:test|all\((.*)\))\)\]', row)
    # any(test, ...) and not(test) inside of it do not say so.
    return bool(m) and (m[1] is None or 'test' in [x.strip() for x in re.sub(r'\((?:[^()]|\([^()]*\))*\)', '()', m[1]).split(',')])


def rust_tests(rows):
    """From #[cfg(test)] in front of a module to the bracket that closes the module."""
    blocks, end = [], 0
    for i, row in enumerate(rows):
        if i < end or not only_for_tests(row): continue
        follows = next((x for x in rows[i + 1:] if x.strip() and not x.startswith(('#[', '//'))), '')
        if not re.match(r'(?:pub(?:\(\w+\))? )?mod \w+ \{\s*$', follows): continue
        # A "}" inside a text over several lines does not count: no empty line comes after it.
        end = next((n + 1 for n in range(i + 1, len(rows)) if rows[n].rstrip() == '}' and not ''.join(rows[n + 1:n + 2]).strip()), len(rows))
        blocks.append([i + 1, end])
    return blocks


def erlang_tests(rows):
    """From -ifdef(TEST). to its -else. or -endif."""
    blocks, open_, begin = [], [], None
    for n, row in enumerate(rows, 1):
        word = re.match(r'-\s*(ifdef|ifndef|if|else|elif|endif)\b(?:\s*\(\s*(\w+))?', row)
        if not word: continue
        if word[1] in ('ifdef', 'ifndef', 'if'):
            open_.append(word[1] == 'ifdef' and word[2] == 'TEST' and begin is None)
            if open_[-1]: begin = n
        elif open_:
            if open_[-1]: blocks.append([begin, n]); open_[-1], begin = False, None
            if word[1] == 'endif': open_.pop()
    return blocks


# ---------------------------------------------------------------- pages

def straight(ch): return unicodedata.category(ch)[0] in 'LN' and unicodedata.bidirectional(ch) in ('L', 'EN')


def plain(text, most=200):
    """Text of a scanned project for a page: no character of it can end a cell, open a link, a tag or a formula, or turn the direction."""
    text = str(text)
    if len(text) > most: text = text[:most - 1] + '…'
    out = []
    for i, ch in enumerate(text):
        if ch == '_': out.append('_' if 0 < i < len(text) - 1 and text[i - 1].isalnum() and text[i + 1].isalnum() else '&#95;')
        elif ch in '\\`*[]<>&|~{}^': out.append(f'&#{ord(ch)};')
        elif ch.isascii() and ch.isprintable() and ch != '$' or ch == '…' or straight(ch): out.append(ch)
        else: out.append(urllib.parse.quote(ch, safe='', errors='replace'))
    text = re.sub(r'(?i)(www)\.', r'\1&#46;', ''.join(out)).replace('://', '&#58;//')
    return re.sub(r'(?<=[\w.+-])@(?=[\w-]+\.)', '%40', text)


def code(text, most=200):
    """The same inside a code span, where GitHub reads no entities."""
    text = str(text)
    if len(text) > most: text = text[:most - 1] + '…'
    return '`' + ''.join(ch if ch.isascii() and ch.isprintable() and ch not in '`|\\' or ch == '…' or straight(ch) else urllib.parse.quote(ch, safe='', errors='replace') for ch in text) + '`'


def day(date): return f'{date.day} {date:%B %Y}'


def inside(facts): return 'package' in facts


# The archives that a package or an image is made of say nothing to a reader.
WRAPPING = re.compile(r'^(?:([^!/]+)\.\w+!/\1|[^!/]+)(?:!/(?:content|data\.tar(?:\.\w+)?|[0-9a-f]{64}(?:/layer)?(?:\.tar)?|blobs/sha256/[0-9a-f]{64}))*!/(?:\./)?')


# Where a block stands inside a program. The number is another one after every build.
OFFSET = re.compile(r'!/embedded-(?:pem|der|hex)(?:-at)?-\d+(?=!/|$)')


def listed(words):
    """One word, "a and b", or "a, b and c"."""
    *first, last = words
    return f"{', '.join(first)} and {last}" if first else last


class Places:
    """Where the entries of one list stand, as a page shows it."""
    def __init__(self, p, facts):
        self.facts, self.within, (self.aside, self.keep) = facts, facts.get('tests', {}), aside_of(p)
        self.words, self.known = [*ASIDE, *(words for words in p.get('without', {}) if words not in ASIDE)], {}

    def why(self, o):
        """The words for a place that the tables leave out, such as "tests". None for the code of the project."""
        path, line = o['location'], o.get('line')
        if path not in self.known:
            at = OFFSET.sub('', path)
            self.known[path] = None if self.keep and self.keep.search(at) else next((words for words, pattern in self.aside if pattern.search(at)), None)
        return self.known[path] or ('tests' if line and any(first <= line <= last for first, last in self.within.get(path, ())) else None)

    def told(self, words):
        """These words in the order of a page, the folders last: tests, documentation and the folders `scripts` and `ci`."""
        words = [w for w in self.words if w in words]
        folders = [w for w in words if w.startswith('`')]
        return listed([w for w in words if w not in folders] + ([f"the folder{'s' if len(folders) > 1 else ''} {listed(folders)}"] if folders else []))

    def real(self, *entries):
        """The places that the tables show, each one once."""
        seen = {}
        for o in (o for c in entries for o in spots(c) if not self.why(o)): seen.setdefault((o['location'], o.get('line')), o)
        return list(seen.values())

    def file(self, o):
        """The file of a place, by a name that is the same in the next version. The name of a package has the version in it."""
        return OFFSET.sub('', WRAPPING.sub('', o['location'], count=1) if inside(self.facts) else o['location'])

    def show(self, o):
        path, line = o['location'], int(o['line']) if o.get('line') else None
        if inside(self.facts):
            # There is no page of the source to lead to.
            path, sign = WRAPPING.sub('', path, count=1), o.get('symbol') or ''
            return code(path) + (f', line {line}' if line and '!/' not in path else f' ({plain(sign)})' if re.match('[A-Z]+_', sign) else '')
        if '!/' in path: return code(path)
        path = (self.facts['folder'] + '/' if 'folder' in self.facts else '') + path
        name = plain(path) + (f':{line}' if line else '')
        if path.startswith('/') or {'.', '..'} & set(path.split('/')): return name
        return f"[{name}]({address(self.facts['repo'])}/blob/{self.facts['commit']}/{urllib.parse.quote(path, errors='replace')}{f'#L{line}' if line else ''})"

    def cell(self, places):
        # The programs of a package are few, and a reader looks for the one in use.
        most = 5 if inside(self.facts) else 3
        return '<br>'.join(map(self.show, places[:most])) + (f'<br>and {len(places) - most} more' if len(places) > most else '')


def table(title, head, rows, most=300, mark='##', word=''):
    if not rows: return ''
    more = f'\nAnd {len(rows) - most} more in the file.\n' if len(rows) > most else ''
    return f"{mark} {title}\n\n" + (word + '\n\n' if word else '') + f"| {' | '.join(head)} |\n|{'---|' * len(head)}\n" + ''.join(f"| {' | '.join(r)} |\n" for r in rows[:most]) + more + '\n'


ASKED = re.compile(r'(.+?)(?: ([<>=~^!*\d].*?|v\d.*?))? \([^()]*, (asked for|version not settled)\)')


PACKED = re.compile(r'.* \((?:\w+ package )?([^(),]+)(?:, (?:asked for|version not settled))?\)')


def twins(*docs):
    """The names of libraries that more than one package goes by, such as "Bouncy Castle for Java", or "bcrypt" on npm and on PyPI."""
    packages = collections.defaultdict(set)
    for c in (c for doc in docs for c in doc['components']):
        if (what := label(c)) and what[0] == 'library' and (m := PACKED.fullmatch(c['name'])): packages[what[1]].add(m[1])
    return {name for name, several in packages.items() if len(several) > 1}


SEEN_IN = {'settings': 'settings file', 'text': 'documentation', 'compiled-program': 'program'}


def label(c, several=()):
    """How the tables name an entry: (kind, name, what tells two of the same name apart). None when they do not show it.
    A library whose name is one of "several" gets the name of its package, too."""
    name, version = c['name'], c.get('version') or ''
    if kind(c) == 'library':
        if version: short, shown, asked = re.sub(r' \(.*\)$', '', name).removesuffix(' ' + version).strip(), version, ''
        elif m := ASKED.fullmatch(name):
            other = 'another module stands in for it' if 'another one stands in for it' in name else 'not named there'
            short, shown, asked = m[1], f'{m[2]} ({m[3]})' if m[2] else other, 'asked for'
        else: return None
        if short in several and (m := PACKED.fullmatch(name)): short += f' ({m[1]})'
        return 'library', short, shown, asked
    if kind(c) == 'algorithm' and not name.startswith('Unknown'): return 'algorithm', name, ''
    if kind(c) == 'protocol':
        # Where the entry names no program, the list still says whether it is code or a settings file.
        seen = next((SEEN_IN.get(q['value'], 'code') for q in c.get('properties', []) if q['name'] == 'qnsqy-cbom:seenIn'), 'code')
        m = re.match(r'^(\S+)(?: ([\d.]+))? settings: (.+?)(?:, [^,]+)?$', name)
        return ('protocol', m[1], m[2] or '', seen if m[3] == 'TLS settings' else m[3]) if m else ('protocol', name, '', seen)
    return None


def libraries_of(places, doc, several):
    """The libraries of a list with the places that a table shows. One that is only asked for counts when no file settles its version."""
    found = [(what, real) for c in doc['components'] if (what := label(c, several)) and what[0] == 'library' and (real := places.real(c))]
    settled = {what[1] for what, _ in found if not what[3]}
    return [(what, real) for what, real in found if not what[3] or what[1] not in settled]


def image_changes(p, before, now, program):
    """Which libraries in the images are new, gone or of another version."""
    def view(docs):
        """Library, and the file it is in -> its versions, and the file by its full name. A version in the name of the file is no other file."""
        found = collections.defaultdict(lambda: (set(), set()))
        for key, doc in docs.items():
            for path, file in contents(doc).items():
                for name, version in held(file):
                    versions, paths = found[key, re.sub(r'\d+(\.\d+)+', '#', path), name]
                    versions.add(version or 'without a version'); paths.add(path)
        return found
    was, is_ = view(before[2]), view(now[2])
    same = collections.defaultdict(list)
    for at in sorted(set(was) | set(is_)):
        left, right = (', '.join(sorted(x[at][0], key=lambda v: (number(v), v))) if at in x else 'not there' for x in (was, is_))
        if left != right: same[plain(at[2]), plain(left), plain(right)] += sorted((is_ if at in is_ else was)[at][1])
    rows = [(name, '<br>'.join(map(code, paths[:3])) + (f'<br>and {len(paths) - 3} more' if len(paths) > 3 else ''), left, right) for (name, left, right), paths in sorted(same.items(), key=lambda r: (r[0][0].lower(), r[0]))]
    title = f"What changed since {version_shown(before[1])}"
    return table(title, ('Library', 'File', 'Before', 'Now'), rows, 60) or f'## {title}\n\nNo library in the images is new, gone or of another version.\n\n'


# What a server or a client is told to use, with the word for it on a page.
SETTINGS = {'tls.groups': 'groups', 'tls.cipherList': 'cipher suites', 'tls.cipherSuites13': 'cipher suites of TLS 1.3', 'tls.maxVersion': 'highest version',
            'ssh.KexAlgorithms': 'key exchange', 'ssh.Ciphers': 'ciphers', 'ssh.MACs': 'MACs', 'ssh.HostKeyAlgorithms': 'host keys'}


class View:
    """What a page shows of one list, by name, for the comparison of two versions."""
    def __init__(self, p, facts, doc, touched, several):
        self.places = Places(p, facts)
        self.names, self.found, self.versions, self.settings = collections.defaultdict(set), collections.defaultdict(list), collections.defaultdict(set), collections.defaultdict(dict)
        for what, _ in libraries_of(self.places, doc, several): self.versions[what[:2]].add(what[2])
        for c in doc['components']:
            what = label(c, several)
            if not what: continue
            name = what[:2] if what[0] == 'library' else what
            real = self.places.real(c)
            self.names[name].update(words for o in spots(c) if (words := self.places.why(o)))
            self.found[name] += real
            if real and what[0] == 'protocol':
                for q in c.get('properties', []):
                    word = SETTINGS.get(q['name'].removeprefix('qnsqy-cbom:'))
                    if word: self.settings[what[1], word, self.places.file(real[0])].setdefault(', '.join(re.split(r'\s*[|:,]\s*', q['value'])), real[0])
        self.touched = {name for c in doc['components'] if c['bom-ref'] in touched and (name := label(c, several))}

    def files(self, name): return {self.places.file(o) for o in self.found.get(name, [])}

    def cell(self, name):
        if self.found.get(name): return self.places.cell(self.found[name])
        if name not in self.names: return 'not in the list'
        return 'in the list only in ' + self.places.told(self.names[name]) if self.names[name] else 'in the list, but without a place'


def compared(p, before, now, program):
    """The entries of two lists that differ, found by the program itself."""
    with tempfile.TemporaryDirectory() as t:
        out = pathlib.Path(t) / 'diff.json'
        r = subprocess.run([str(program()), 'diff', *(str(folder / f"{p['key']}.cbom.json") for folder, _, _ in (before, now)), '--format', 'json', '--output', str(out)], env=clean_env(t), stdin=subprocess.DEVNULL, capture_output=True, timeout=600)
        if r.returncode: raise Stop(f'the comparison ended with {r.returncode}')
        said = json.loads(out.read_text(encoding='utf-8'))['assets']
    return {a['ref'] for a in said['new'] + said['gone']} | {a['asset']['ref'] for a in said['changed']}


def changes(p, before, now, program):
    """What is different from the list before: algorithms that are new or gone, other versions of libraries, other settings.
    What the tables of the page leave out, and entries that only stand in other places, are not told."""
    touched = compared(p, before, now, program)
    several = twins(before[2][p['key']], now[2][p['key']])
    old, new = (View(p, facts, docs[p['key']], touched, several) for _, facts, docs in (before, now))
    names = sorted(old.touched | new.touched, key=lambda n: (n[1].lower(), n))
    def those(sort, there, not_there): return [n for n in names if n[0] == sort and there.found.get(n) and not not_there.found.get(n)]
    def shown(n): return plain(n[1]) + (f' {plain(n[2])}'.rstrip() + f', {plain(n[3])}' if n[0] == 'protocol' else '')
    fresh, gone = those('algorithm', new, old), those('algorithm', old, new)
    rows = []
    # One size in the place of another, such as RSA-3072 for RSA-2048, is the change that says most.
    for a in list(fresh):
        same = [b for b in gone if re.sub(r'\d+', '#', a[1]) == re.sub(r'\d+', '#', b[1]) and new.files(a) & old.files(b)]
        if len(same) != 1: continue
        fresh.remove(a); gone.remove(same[0])
        rows.append((f'{plain(same[0][1])}, now {plain(a[1])}', old.cell(same[0]), new.cell(a)))
    rows += [(shown(n), old.cell(n), new.cell(n)) for n in fresh + gone]
    for name in sorted({n[:2] for n in names if n[0] == 'library'}, key=lambda n: n[1].lower()):
        left, right = (sorted(x.versions.get(name, ()), key=lambda v: (number(v), v)) for x in (old, new))
        if left != right: rows.append((plain(name[1]), *(', '.join(map(plain, versions)) or x.cell(name) for x, versions in ((old, left), (new, right)))))
    rows += [(shown(n), old.cell(n), new.cell(n)) for n in those('protocol', new, old) + those('protocol', old, new)]
    for at in sorted(set(old.settings) & set(new.settings)):
        left, right = old.settings[at], new.settings[at]
        if set(left) != set(right): rows.append((f"{plain(at[0])}, {at[1]} in {new.places.show(next(iter(right.values())))}", *('<br>'.join(map(plain, sorted(x))) for x in (left, right))))
    moved = sum(1 for n in names if n[0] != 'library' and old.found.get(n) and new.found.get(n) and old.files(n) != new.files(n))
    text = f'## What changed since {version_shown(before[1])}\n\n'
    if rows: text += '| | Before | Now |\n|---|---|---|\n' + ''.join(f"| {' | '.join(r)} |\n" for r in rows[:40]) + (f'| and {len(rows) - 40} more | | |\n' if len(rows) > 40 else '') + '\nThis compares what the two lists name, so code that is only written in another way can count as a change, too. '
    else: text += 'No algorithm, library or setting is new, gone or of another version. '
    if moved: text += f"{moved} {'entry is' if moved == 1 else 'entries are'} in both versions, but not in the same files. "
    return text + f"What the tables below leave out is left out here, too. The whole comparison:\n\n```\nnpx qnsqy-cbom diff ../{before[0].name}/{p['key']}.cbom.json {p['key']}.cbom.json\n```\n\n"


def version_shown(facts):
    return f"{facts['branch']}, {day(datetime.date.fromisoformat(facts['date']))}" if 'branch' in facts else facts['version']


LATER = re.compile(r'\b(?:replaced|removed) by layer \d+ of image \d+')
PACKAGE = re.compile(r'(.*/(?:site-packages|dist-packages|node_modules)/[^/!]+)/(?!.*\.(?:so|a|node|dll|exe)\b).+')


def family(c):
    """The library that an entry names: OpenSSL for "OpenSSL 3.5.10" and for "libssl.so.3 (OpenSSL)"."""
    m = re.fullmatch(r'(\S+\.(?:so|a|dll|dylib)\S*) \((.+)\)', c['name'])
    if m: return m[1] if 'not known to this tool' in m[2] else m[2]
    return c['name'].replace(' ' + c['version'], '', 1) if c.get('version') else c['name']


def contents(doc):
    """What each file of an image holds: its libraries, those it is linked with, algorithms, certificates and other keys.
    A file that a later layer replaces or removes is not in the image any more."""
    found = collections.defaultdict(lambda: collections.defaultdict(set))
    for c in doc['components']:
        what = kind(c)
        for o in spots(c):
            said = o.get('additionalContext') or ''
            if LATER.search(said): continue
            path = WRAPPING.sub('', o['location'], count=1)
            if what == 'library' and 'is linked with' in said: found[path]['linked'].add(family(c))
            elif what == 'library': found[path]['library'].add((family(c), c.get('version') or ''))
            elif what == 'certificate' or what == 'related-crypto-material': found[path][what].add(c['bom-ref'])
            elif what == 'algorithm' and not c['name'].startswith('Unknown'): found[path][what].add(c['name'])
    return found


# The one name for all calls whose algorithm comes from a variable, a setting or a key. In a source they have a table of their own.
CHOSEN = 'Unknown (chosen at run time)'

# Where a list ends, these sentences tell the reader where the rest stands.
MODULES = 'Of the modules in a Go program, this list names only libraries of cryptography, with a release of their own and one main version of each. The program itself names all of its modules: `go version -m FILE`.\n\n'
OPENSSL = 'Of a compiled OpenSSL, {} the version and many of its algorithms. What else that version offers stands in its [release notes](https://github.com/openssl/openssl/blob/master/NEWS.md): X25519, Ed25519 and TLS 1.3, for example, and from 3.5 on also ML-KEM, ML-DSA and SLH-DSA.'


def brings_more(c):
    """Whether this is a compiled OpenSSL of 3.5 or newer, a file or a package of the system. The library of a language, such as "Ruby OpenSSL 4.0.2", is something else."""
    m = kind(c) == 'library' and re.fullmatch(r'OpenSSL (?:\d+:)?(\d{1,4})\.(\d{1,4})(?!\d)\S*(?: \(\w+ package\))?', c['name'])
    return bool(m) and (int(m[1]), int(m[2])) >= (3, 5)


def elsewhere(doc, there):
    """The sentences on where the rest of the libraries in a program stands. THERE tells which places of an entry count."""
    here = [c for c in doc['components'] if kind(c) == 'library' and there(c)]
    return (OPENSSL.format('this list has') + '\n\n' if any(map(brings_more, here)) else '') + (MODULES if any(c['name'].startswith('Go standard library ') for c in here) else '')


def in_words(names, most=8):
    """Names of entries that only the file has, each once."""
    names = sorted(set(names), key=natural)
    return [*map(code, names[:most]), *([f"{len(names) - most} more name{'s' if len(names) - most > 1 else ''}"] if len(names) > most else [])]


def only_in_file(where, doc):
    """What the list of a source or a package has and its tables have not: the words for the places that they leave out, and the entries that no table has a row for.
    A certificate can name a person, so there is only a number of them."""
    package, left, keys, names = inside(where.facts), set(), collections.Counter(), set()
    # A package has a table of its certificates, and that names the key of each, too.
    told = {a.get('ref') for c in doc['components'] if package and kind(c) == 'certificate' and where.real(c) for a in c['cryptoProperties'].get('certificateProperties', {}).get('relatedCryptographicAssets', [])}
    for c in doc['components']:
        left.update(words for o in spots(c) if (words := where.why(o)))
        real = where.real(c)
        if not real or label(c): continue
        if kind(c) == 'certificate': keys['certificate'] += not package
        elif kind(c) == 'related-crypto-material' and c['cryptoProperties'].get('relatedCryptoMaterialProperties', {}).get('type') == 'public-key': keys['public key'] += c['bom-ref'] not in told
        elif c['name'] == CHOSEN and not package and all(o.get('symbol') for o in real): pass
        else: names.add(c['name'])
    return left, [f"{keys[k]} {k}{'s' if keys[k] > 1 else ''}" for k in ('certificate', 'public key') if keys[k]] + in_words(names)


def on_the_tables(p, where, doc):
    """The sentences of a page on its own tables: what they leave out, what only the file has, and what the scan did not read."""
    left, more = only_in_file(where, doc)
    these, said = 'the tables below', []
    if inside(where.facts):
        said.append(f"The tables below name {'what' if left or more else 'everything that'} was found inside, libraries included. {p['name']} may use only a part of it.")
        these = 'the tables'
    if left: said.append(f"{these.capitalize()} leave out {where.told(left)}. The file has these places{f' too, and also {listed(more)}, which the tables do not show' if more else ', too'}.")
    elif more: said.append(f'The file also has {listed(more)}, which {these} do not show.')
    elif not said: said.append('The tables below name everything in it.')
    if where.facts.get('ignore'): said.append(f"The scan did not read {listed([code(re.sub(r'^[*][*]/|/[*][*]$', '', x)) for x in where.facts['ignore']])}.")
    return ' '.join(said)


def held(file):
    """The libraries in a file, each once: a "3" beside a "3.5.10" says nothing more."""
    return sorted((n, v) for n, v in file['library'] if not any(n == m and w != v and (not v or w.startswith(v + '.')) for m, w in file['library']))


def image_tables(doc, mark, most=25):
    """One row for each file of an image, because a library alone has hundreds of algorithms."""
    found = contents(doc)
    keys = {path: file for path, file in found.items() if file['certificate'] or file['related-crypto-material']}
    rest = {}
    for path, file in found.items():
        if file['library']: rest[path] = file
        elif file['algorithm'] and path not in keys:
            # The source files of a package count as one.
            m = PACKAGE.fullmatch(path)
            one = rest.setdefault(m[1] + '/' if m else path, collections.defaultdict(set))
            for k in ('linked', 'algorithm'): one[k] |= file[k]
    order = sorted(rest, key=lambda path: (not rest[path]['library'], -len(rest[path]['algorithm']), path))
    last = sum(bool(rest[path]['library']) for path in order) + most
    rows = []
    for path in order[:last]:
        file, libraries = rest[path], held(rest[path])
        names = [plain(n) for n, _ in libraries] or (['linked with ' + plain(', '.join(sorted(file['linked'])))] if file['linked'] else [])
        rows.append((code(path), '<br>'.join(names), '<br>'.join(plain(v) for _, v in libraries), str(len(file['algorithm']) or '')))
    text = table('Libraries and programs', ('File', 'Library', 'Version', 'Algorithms'), rows, mark=mark)
    if len(order) > last:
        n = len(rest[order[last]]['algorithm'])
        text += f"And {len(order) - last} more file{'s' if len(order) - last > 1 else ''} with {'at most ' + str(n) + ' algorithms each' if n > 1 else 'one algorithm each'}.\n\n"
    text += elsewhere(doc, lambda c: [o for o in spots(c) if not LATER.search(o.get('additionalContext') or '')])
    folders = collections.defaultdict(list)
    for path in keys: folders[path.rsplit('/', 1)[0] + '/' if '/' in path else ''].append(path)
    rows = []
    for folder, paths in folders.items():
        for some in [paths] if len(paths) > 2 and folder else [[path] for path in paths]:
            counts = [len(set().union(*(keys[path][k] for path in some))) for k in ('certificate', 'related-crypto-material')]
            # The key of a certificate stands in the list, too.
            rows.append((counts[0], max(0, counts[1] - counts[0]), code(folder) + f' ({len(some)} files)' if len(some) > 1 else code(some[0])))
    rows = [(path, str(n or ''), str(m or '')) for n, m, path in sorted(rows, key=lambda r: (-r[0], -r[1], r[2]))]
    return text + table('Certificates and public keys', ('File', 'Certificates', 'Other public keys'), rows, 40, mark)


def page_of_images(p, facts, docs, change=''):
    """The page of a project that comes as container images."""
    images, link = facts['images'], f"[{p['name']}]({address(facts['repo'])})"
    made = datetime.datetime.fromisoformat(docs[images[0]['key']]['metadata']['timestamp'])
    rows = [(f"`{i['image']}`", day(datetime.date.fromisoformat(i['date'])), f"`sha256:{i['sha256']}`", f"[{i['key']}.cbom.json]({i['key']}.cbom.json)") for i in images]
    calls = []
    for i in images:
        at = f"{i['image'].rsplit(':', 1)[0]}@sha256:{i['sha256']}"
        calls.append(f"docker pull {at}\ndocker save {at} -o {i['key']}.tar\n" + call(i['key'] + '.tar', facts, i['key'], i['name'], i['version']))
    several = len(images) > 1
    unknown = in_words(c['name'] for doc in docs.values() for c in doc['components'] if kind(c) == 'algorithm' and c['name'].startswith('Unknown') and any(not LATER.search(o.get('additionalContext') or '') for o in spots(c)))
    return f"""# {p['name']} {facts['version']}

The cryptography in {p['what'] if 'what' in p else 'the ' + ('two', 'three', 'four', 'five', 'six')[len(images) - 2] + ' container images' if 1 < len(images) < 7 else 'the container images' if several else 'the container image'} of {link} {facts['version']}{', ' + p['about'] if 'about' in p else ''}, listed with [qnsqy-cbom]({TOOL}) {facts['tool']} on {day(made)}. {'Each image is' if several else 'It is'} the one for Linux on x86-64 with this digest:

| Image | Made on | Digest | CycloneDX file |
|---|---|---|---|
{''.join('| ' + ' | '.join(r) + ' |' + chr(10) for r in rows)}
The tables below have one row for each file with cryptography. The number says how many algorithms a file holds, each size and mode counted, and not how many of them {p['name']} uses. Where no library is named, the file is a settings file, source code, or a program that does not say which library it holds or calls. A file that a later layer of the image replaces stands only in the CycloneDX file.{f" So do{'es' if len(unknown) == 1 else ''} {listed(unknown)}, which the number leaves out." if unknown else ''}

Make it yourself:

```
{(chr(10) * 2).join(calls)}
```

{change}""" + ''.join((f"## {i['image'].rsplit(':', 1)[0].rsplit('/', 1)[1]}\n\n" if several else '') + image_tables(docs[i['key']], '###' if several else '##') for i in images) + 'See [about these files](../../../README.md#about-these-files).\n'


def call(target, facts, key, name, version):
    shown = f'"{name}"' if re.fullmatch(r'[\w-]+( [\w-]+)+', name) else shlex.quote(name)
    return ' '.join(['npx qnsqy-cbom scan', target, *map(shlex.quote, options(facts)), '--target-name', shown, '--target-version', version, '--output', f'{key}.cbom.json'])


def page(p, facts, docs, change=''):
    """The page of one version."""
    if 'images' in facts: return page_of_images(p, facts, docs, change)
    key, version, doc = p['key'], facts['version'], docs[p['key']]
    where, link = Places(p, facts), f"[{p['name']}]({address(facts['repo'])})"
    made = datetime.datetime.fromisoformat(doc['metadata']['timestamp'])
    if 'package' in facts:
        of = f"{p.get('what', 'the package')} `{facts['package']}` of {link}{', ' + p['about'] if 'about' in p else ''} (SHA-256 `{facts['sha256']}`)"
        get, target = f"curl -LO {address(facts['repo'])}/releases/download/{facts['tag']}/{facts['package']}", facts['package']
        if 'unpack' in facts: get, target = f"{get}\nmkdir {key}\ntar -xf {facts['package']} -C {key}", key
    else:
        name, at = facts['repo'].split('/')[1], address(facts['repo'])
        of = f"{p.get('what', 'the source')} of {link} " + (f"(`{facts['branch']}`, {day(datetime.date.fromisoformat(facts['date']))})" if 'branch' in facts else version)
        # A tag stays where it is. A branch moves on, so the commands ask for the commit of the list and not for the newest one.
        get = f"git clone --depth 1 --branch {facts['tag']} {at}" if 'tag' in facts else f"git init {name}\ngit -C {name} fetch --depth 1 {at} {facts['commit']}\ngit -C {name} checkout FETCH_HEAD"
        # The commands stay outside of the project: npx reads the package.json of the folder that it is in, and one that asks for pnpm stops it.
        target = f"{name}/{facts['folder']}" if 'folder' in facts else name
    entries = collections.defaultdict(list)
    for c in doc['components']:
        what = label(c)
        if what: entries[what[0]].append((what, c))
    algorithms = collections.defaultdict(list)
    for what, c in entries['algorithm']: algorithms[what[1]].append(c)
    algorithms = sorted(((plain(n), where.cell(where.real(*cs))) for n, cs in algorithms.items() if where.real(*cs)), key=lambda r: r[0].lower())
    # A reader who misses an algorithm finds here where it is chosen. In a package these are functions that a program could call, and that says little.
    calls = [] if inside(facts) else [(code(o['symbol']), where.show(o)) for c in doc['components'] if c['name'] == CHOSEN
                                      for o in sorted(where.real(c), key=lambda o: (natural(o['location']), o.get('line') or 0)) if o.get('symbol')]
    libraries = [(plain(what[1]), plain(what[2]), where.cell(real)) for what, real in sorted(libraries_of(where, doc, twins(doc)), key=lambda r: r[0][1].lower())]
    settings = collections.defaultdict(set)
    for what, c in entries['protocol']:
        real = where.real(c)
        if real: settings[where.cell(real), what[1], what[3]].add(what[2])
    same = collections.defaultdict(list)
    for (at, n, by), versions in settings.items(): same[plain(n + (' ' + listed(sorted(filter(None, versions))) if any(versions) else '')), plain(by)].append(at)
    protocols = sorted((n, by, at) for (n, by), ats in same.items() for at in (['<br>'.join(sorted(ats)[:3]) + f'<br>and {len(ats) - 3} more'] if len(ats) > 5 else ats))
    certificates = []
    names = {c['bom-ref']: c['name'] for c in doc['components']}
    for c in doc['components']:
        if not inside(facts) or kind(c) != 'certificate' or not where.real(c): continue
        of_it = c['cryptoProperties']['certificateProperties']
        said = {a['type']: names.get(a['ref'], '') for a in of_it.get('relatedCryptographicAssets', []) if a.get('ref')}
        certificates.append((plain(re.sub(r'.*\bCN=', '', c['name'])), plain(said.get('publicKey', '').removesuffix(' public key')), plain(said.get('algorithm', '')), plain(of_it.get('notValidAfter', '')[:10]), where.cell(where.real(c))))
    silent = sum(q['name'] == 'qnsqy-cbom:scan.notUnderstoodPath' and 'only fixed tables tell' in q['value'] for q in doc['metadata'].get('properties', []))
    note = f'\nPrograms in it that name none of their cryptographic functions: {silent}. Of these, the list has algorithms with fixed numbers of their own, such as SHA-256. The rest stands in the source.\n' if silent and inside(facts) else ''
    return f"""# {p['name']}{'' if 'branch' in facts else ' ' + version}

The cryptography in {of}, listed with [qnsqy-cbom]({TOOL}) {facts['tool']} on {day(made)}.

**[{key}.cbom.json]({key}.cbom.json)** is the list as a CycloneDX {plain(doc['specVersion'])} file. {on_the_tables(p, where, doc)}
{note}
Make it yourself:

```
{get}
{call(target, facts, key, p['name'], version)}
```

{change}""" + table('Algorithms', ('Algorithm', 'Where'), algorithms) \
        + table('Chosen at run time', ('Call', 'Where'), calls, word='The list has the place of each of these calls. Most often the algorithm comes from a variable, a setting or a key. In the file they stand under "Unknown (chosen at run time)".') \
        + table('Certificates', ('Name', 'Key', 'Signed with', 'Valid until', 'Where'), sorted(certificates)) \
        + table('TLS settings' if all(r[0].startswith('TLS') for r in protocols) else 'Settings of TLS and other protocols', ('Protocol', 'Set in', 'Where'), protocols) \
        + table('Libraries of cryptography', ('Library', 'Version', 'Where'), libraries) \
        + (elsewhere(doc, where.real) if inside(facts) else '') \
        + 'See [about these files](../../../README.md#about-these-files).\n'


def front(data, got):
    """The front page, from what lies in the folders."""
    have = {p['key']: lists(p['key']) for p in data['projects']}
    older = any(len(x) > 1 for x in have.values())
    rows, twice = [], collections.Counter(p['name'] for p in data['projects'])
    for p in sorted(data['projects'], key=lambda p: (p['name'].lower(), 'images' in p, 'package' in p)):
        if not have[p['key']]: continue
        (folder, facts), *rest = have[p['key']]
        at = f"lists/{p['key']}/{folder.name}"
        # The first row of a project is its source. A second one says what it is.
        sort = ', container image' if 'images' in p else ', ' + p.get('what', 'the package of the release').removeprefix('the ') if 'package' in p else ''
        rows.append(f"| [{p['name']}{sort if twice[p['name']] > 1 else ''}]({at}) | {version_shown(facts)} | {'<br>'.join(f'[{key}.cbom.json]({at}/{key}.cbom.json)' for key, _, _ in files(p, facts))} |" + (' ' + '<br>'.join(f"[{version_shown(f)}](lists/{p['key']}/{d.name})" for d, f in rest) + ' |' if older else '') + '\n')
    names, folders, found = got
    after = found[True, 'quantum']
    those = [(f'[{names[key]}]({folders[key]})', version_shown(have[key][0][1]), ', '.join(plain(row) for row in sorted(after, key=natural) if key in after[row]))
             for key in sorted({key for at in after.values() for key in at}, key=lambda key: names[key].lower())]
    return f"""# CBOM examples

Lists of the cryptography inside open-source projects: algorithms, certificates, public keys, TLS settings and libraries, each with its place in the code. Such a list is called a Cryptography Bill of Materials (CBOM).

**Look up a project, an algorithm or a library:** https://quantumsequrity.github.io/cbom-examples/ . The same on one page: [INDEX.md](INDEX.md).

Make a list of your own project with [qnsqy-cbom]({TOOL}). It is open source (Apache-2.0) and works fully offline, on Linux, macOS and Windows:

```
npx qnsqy-cbom scan . --output cbom.json
```

Such a list also goes into OWASP Dependency-Track 5: [how](docs/DEPENDENCY-TRACK.md). In a GitLab pipeline: [how](docs/GITLAB.md). In Harbor: [keep the list beside the image](docs/HARBOR.md).

To test how a program matches names of algorithms: [all names in these lists](names/README.md).

What 479 names from JOSE, SSH and object identifiers stand for, and which name of the CycloneDX registry fits each one: [a table](identifiers/README.md).

Which TLS groups and which curves for signature keys 116 projects have in their code, and which documents of CFRG go above 128 bits: [four tables](groups/README.md).

Test vectors for suites above 128 bits: [HPKE and others](vectors/README.md).

Files to practise with, from our free course on such lists: [a small made-up shop](practice/README.md).

How SSH keys, a certificate and settings look in CycloneDX: [an example](ssh/README.md).

""" + table('Lists that name a post-quantum algorithm', ('Project', 'Version', 'Algorithms'), those, 1000, word=f'From the newest list of each source, without tests, examples and documentation. The page of a project says where each one stands and what it leaves out. {OTHERS}') + f"""## All projects

| Project | Version | CycloneDX file |{' Older lists |' if older else ''}
|---|---|---|{'---|' if older else ''}
{''.join(rows)}
## About these files

* Each list was made from the public source or package of the project, with the command on its page.
* These files name, they do not judge: how the tool rates an algorithm, a setting or a library is left out. Left out, too, are private keys, keystores, password hashes, signatures, mail addresses and what a certificate marks as the name of a person.
* The projects did not make or check these files.
* You maintain one of these projects, or want yours in the list? [Open an issue]({SITE}quantumsequrity/cbom-examples/issues).

Did a list help you? [qnsqy-cbom]({TOOL}), the scanner that makes them, is open source. Give it a star, or share it with someone who needs it.
"""


# ---------------------------------------------------------------- the index

def after_quantum(c): return any(q['name'] == 'qnsqy-cbom:quantum' and q['value'] in ('post-quantum', 'hybrid') for q in c.get('properties', []))


def rows_of(c):
    """Where the index shows an algorithm: its row, and the rest of its name. AES-256-GCM is "GCM" in the row AES-256."""
    name, facts = c['name'], c['cryptoProperties'].get('algorithmProperties', {})
    if after_quantum(c): m = None
    elif name.startswith('AES'): m = re.fullmatch(r'(AES(?:-\d+)?)-(\D.*)', name)
    elif name.startswith('RSA'): m = re.fullmatch(r'(RSA-(?:OAEP|PSS|PKCS1-1\.5))-(.+)', name)
    elif facts.get('primitive') in ('block-cipher', 'stream-cipher', 'key-wrap', 'mac', 'key-agree') or 'mode' in facts or name.startswith('EC-'): m = re.fullmatch(r'([^-]+)-(.+)', name)
    else: m = re.fullmatch(r'(.+?)-((?:SHA3?|MD|GOSTR)-?\d.*)', name)
    if not m: return [(name, '')]
    # A signature with a key of 2048 bits is also found under RSA-2048.
    return [(m[1], m[2])] + ([('RSA-' + facts['parameterSetIdentifier'], '')] if name.startswith('RSA') and facts.get('parameterSetIdentifier') else [])


REGISTRY = {'cargo': 'crates.io', 'npm': 'npm', 'pypi': 'PyPI', 'composer': 'Packagist', 'gem': 'RubyGems', 'nuget': 'NuGet', 'vcpkg': 'vcpkg'}


def library_of(c):
    """The name of a library in the index, its version, and whether it is only asked for. A file such as libssl.so.3 goes under the library that it is."""
    _, name, version, asked = label(c)
    if asked: version = ASKED.fullmatch(c['name'])[2] or ''
    if (m := re.fullmatch(r'\S+\.(?:so|a|dll|dylib)\S* \((.+)\)', c['name'])) and 'not known to this tool' not in m[1]: name = m[1]
    registry = REGISTRY.get(re.match(r'(?:pkg:(\w+)/)?', c.get('purl') or '')[1])
    return name + (f' ({registry})' if registry else ''), version, asked


def natural(text): return [int(x) if x.isdecimal() else x for x in re.split(r'([0-9]+)', text.lower())]


def folded(items, most=10, sign=', '):
    """A long cell shows its beginning, and the rest after a click."""
    if len(items) <= most + 2: return sign.join(items)
    return sign.join(items[:most]) + f" <details><summary>and {len(items) - most} more</summary>{sign.join(items[most:])}</details>"


def gathered(data):
    """What the tables of the newest list of each project name: the names of the projects, their folders, and what is found."""
    # What stands in a source and what is in a package or an image are two things: (is it a source, sort) -> row -> project -> the rest of the name, or versions.
    names, folders = {}, {}
    found = collections.defaultdict(lambda: collections.defaultdict(lambda: collections.defaultdict(set)))
    for p in data['projects']:
        for folder, facts in lists(p['key'])[:1]:
            try: docs = read_lists(p, folder, facts, data['tool'])
            except Exception: continue  # "check" says which list has a fault.
            key, where, source = p['key'], Places(p, facts), 'commit' in facts
            names[key], folders[key] = p['name'], f'lists/{key}/{folder.name}'
            for c in (c for doc in docs.values() for c in doc['components']):
                what = label(c)
                if not what or what[0] == 'protocol': continue
                # A later layer of an image can replace a file, and a program that is linked with a library does not hold it.
                if not (where.real(c) if 'images' not in facts else [o for o in spots(c) if not re.search(LATER.pattern + '|is linked with', o.get('additionalContext') or '')]): continue
                if what[0] == 'library':
                    name, version, asked = library_of(c)
                    found[source, 'library'][name][key].add((version, asked))
                else:
                    for row, rest in rows_of(c): found[source, 'quantum' if after_quantum(c) else 'other'][row][key].add(rest)
    return names, folders, found


# Without this sentence a reader could take a table of names in the source for a list of who is protected.
OTHERS = 'A project that is not in this table can use one all the same: Go (from 1.24 on) and OpenSSL (from 3.5 on) offer X25519MLKEM768 for TLS when no list of groups is set.'


def index(got):
    """The page on which a reader finds the projects with an algorithm or a library."""
    names, folders, found = got
    def rests(those): return sorted((plain(x) for x in those if x), key=natural)
    def versions(those):
        """A version that is only asked for counts when no file settles one, and a "3" beside a "3.5.10" says nothing more."""
        settled = {v for v, asked in those if not asked} or {v for v, _ in those}
        return rests(v for v in settled if not any(re.match(re.escape(v) + '[.~+-]', w) for w in settled))
    def by_name(keys): return sorted(keys, key=lambda key: names[key].lower())
    def link(key, more=()): return f'[{names[key]}][{key}]' + (f" ({', '.join(more)})" if more else '')
    def by_row(rows, more): return [(plain(row), folded([link(key, more(rows[row][key])) for key in by_name(rows[row])])) for row in sorted(rows, key=natural)]
    def of_project(rows, key): return [' '.join([plain(row), ', '.join(versions(rows[row][key]))]).strip() for row in sorted(rows, key=natural) if key in rows[row]]

    libraries = found[True, 'library']
    many, few = ({row: at for row, at in libraries.items() if (len(at) > 2) == often} for often in (True, False))
    single = [(link(key), folded(of_project(few, key), 20, '; ')) for key in by_name({key for at in few.values() for key in at})]
    whole = [(link(key), folded(of_project(found[False, 'library'], key), sign='; '), folded([plain(row) for sort in ('quantum', 'other') for row in sorted(found[False, sort], key=natural) if key in found[False, sort][row]]))
             for key in by_name({key for (source, _), rows in list(found.items()) if not source for at in rows.values() for key in at})]
    def part(title, word, head, rows): return table(title, head, rows, 1000, word=word)
    return f"""# Find an algorithm or a library

Made from the newest list of each project in [the library](README.md), without tests, examples and documentation. A name leads to the page of the project, which says where the algorithm or the library stands and what is left out. In brackets is the rest of its name, such as the mode, or the version of a library: AES-256 (GCM) is AES-256-GCM.

What a project names in its source and what only sits in a library inside a package or an image are two different things, so packages and images have [a table of their own](#in-packages-and-images).

""" + part('Post-quantum algorithms', OTHERS, ('Algorithm', 'In the source of'), by_row(found[True, 'quantum'], rests)) \
        + part('Other algorithms', '', ('Algorithm', 'In the source of'), by_row(found[True, 'other'], rests)) \
        + part('Libraries', 'Where no file of a project settles the version, the range that it asks for stands there, such as &gt;= 2.1.', ('Library', 'In the source of'), by_row(many, versions)) \
        + part('Libraries in one or two projects', '', ('Project', 'Libraries'), single) \
        + part('In packages and images', 'These are programs together with their libraries. A library such as OpenSSL brings many algorithms, and the project may use only a few of them. ' + OPENSSL.format('these pages have'), ('Project', 'Libraries', 'Algorithms'), whole) \
        + ''.join(f'[{key}]: {at}\n' for key, at in folders.items())


def read(file, most=20 * MEGABYTE):
    """The text of a file of the library, which is a real file and not too long."""
    if file.is_symlink() or not file.is_file(): raise Stop('a file is missing, or it is a link')
    if file.stat().st_size > most: raise Stop(f'a file of more than {most // MEGABYTE} MB')
    return file.read_text(encoding='utf-8')


def read_lists(p, folder, facts, tool):
    """The lists of one version, looked at: key -> list."""
    look_facts(p, facts, folder.name)
    return {key: look(read(folder / f'{key}.cbom.json'), name, version, facts, tool) for key, name, version in files(p, facts)}


def write_pages(p, tool, program, root=LISTS):
    """The pages of one project. A list is compared with the one before it when the same version of the program made both."""
    have = [(folder, facts, read_lists(p, folder, facts, tool)) for folder, facts in lists(p['key'], root)]
    for sort in ('tag', 'branch'):
        line = [x for x in have if sort in x[1]]
        for now, before in zip(line, line[1:] + [None]):
            folder, facts, docs = now
            alike = before and before[1]['tool'] == facts['tool'] and ('images' in facts, 'package' in facts) == ('images' in before[1], 'package' in before[1])
            change = (image_changes if 'images' in facts else changes)(p, before, now, program) if alike else ''
            (folder / 'README.md').write_text(page(p, facts, docs, change), encoding='utf-8')


# ---------------------------------------------------------------- the commands

def one(p, tool, program, out, ref=None):
    """One project from start to end. Gives the version."""
    if ref is None: version, ref = newest(p)
    elif p['find'] == 'branch': version = f"{p['branch']}-{fit(COMMIT, ref, 'the commit')[:7]}"
    else:
        version = version_of(p, ref)
        if not version: raise Stop('this tag does not fit the table')
    docs = {}
    with tempfile.TemporaryDirectory(prefix='cbom-') as t:
        work = pathlib.Path(t)
        if 'images' in p:
            facts = {'version': version, 'repo': p['repo'], 'tag': ref, 'images': []}
            for i in p['images']:
                image = fetch_image(i, version, work)
                docs[i['key']] = scan(i['name'], image['version'], facts, work, i['key'] + '.tar', work, program())
                facts['images'].append(image)
                (work / f"{i['key']}.tar").unlink()
        else:
            at, target, facts = fetch(p, version, ref, work)
            docs[p['key']] = scan(p['name'], version, facts, at, target, work, program())
        for doc in docs.values(): clean(doc)
        if NOT_SORTED: print('left out, because nobody has said yet whether they name or judge:', ', '.join(f'{name} ({n})' for name, n in sorted(NOT_SORTED.items())), flush=True)
        first = next(iter(docs.values()))['metadata']
        facts |= {'made': first['timestamp'][:10], 'tool': first['tools']['components'][0]['version']}
        if 'commit' in facts:
            tests = tests_within(at / target, docs[p['key']])
            if tests: facts['tests'] = tests
        # Nothing comes out of this folder before it has passed every check.
        ready = work / 'ready' / version
        ready.mkdir(parents=True)
        for key, doc in docs.items(): (ready / f'{key}.cbom.json').write_text(json.dumps(doc, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
        (ready / 'source.json').write_text(json.dumps(facts, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
        accept(p, ready, tool, program)
        put(ready, out / p['key'] / version, docs)
    return version


def accept(p, folder, tool, program, also=None):
    """Stops the lists of a version when one of them does not belong in the library. Gives their facts."""
    facts = json.loads(read(folder / 'source.json'))
    docs = read_lists(p, folder, facts, tool)
    if facts['tool'] != tool['version'] or facts['repo'] != p['repo']: raise Stop('the facts do not fit the table')
    if 'tag' in facts and version_of(p, facts['tag']) != facts['version']: raise Stop('the tag does not fit the version')
    for key in docs:
        valid(folder / f'{key}.cbom.json', program())
        if also: second(also, folder / f'{key}.cbom.json')
    page(p, facts, docs)
    return facts


def put(folder, to, keys):
    """Copies the lists of a version and their facts, and no other file."""
    to.mkdir(parents=True, exist_ok=True)
    for name in [*(f'{key}.cbom.json' for key in keys), 'source.json']: (to / name).write_bytes((folder / name).read_bytes())


def valid(file, program):
    """The program's own check against the official schema."""
    with tempfile.TemporaryDirectory() as t:
        r = subprocess.run([str(program), 'validate', str(file)], env=clean_env(t), stdin=subprocess.DEVNULL, capture_output=True, timeout=600)
    if r.returncode: raise Stop('the list does not fit the schema of CycloneDX')


def second(also, file):
    """The same check by the program of CycloneDX."""
    command(str(also.resolve()), 'validate', '--input-file', str(file.resolve()), '--input-version', 'v1_7', '--fail-on-errors')


def take(table, folder, program, also):
    """Lists that other machines have made: each one is looked at again before it comes into the library."""
    done = failed = 0
    for p in table['projects']:
        # GitHub gives each job a folder of its own, so that one project cannot bring a list of another.
        for source in sorted([*(folder / f"list-{p['key']}" / p['key']).glob('*/source.json'), *folder.glob(f"list-{p['key']}~*/{p['key']}/*/source.json"), *(folder / p['key']).glob('*/source.json')]):
            try: facts = accept(p, source.parent, table['tool'], program, also)
            except Exception as e: failed += 1; say(p['key'], e); continue
            put(source.parent, LISTS / p['key'] / facts['version'], [key for key, _, _ in files(p, facts)])
            print(f"{p['key']} {facts['version']}: taken in"); done += 1
    print(f'{done} taken in, {failed} left out')


def say(key, e):
    """A project that is left out, without a word that comes from it."""
    print(f'{key}: left out, ' + (str(e) if isinstance(e, Stop) else f'an error of the kind {type(e).__name__}'), flush=True)
    if TRACE: traceback.print_exception(e)


TRACE = False


def words(given=None):
    """The words of the command line. The project may stand before or after the options, in each version of Python."""
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument('command', choices=('newer', 'one', 'take', 'pages', 'check'))
    a.add_argument('what', nargs='?', help='the key of a project, or a folder with lists')
    a.add_argument('--ref', help='one: this tag or commit and not the newest')
    a.add_argument('--out', type=pathlib.Path, default=LISTS, help='one: write into this folder and not into the library')
    a.add_argument('--tool', type=pathlib.Path, help='the program qnsqy-cbom. Without it the released one is loaded and checked')
    a.add_argument('--also', type=pathlib.Path, help='take, check: the program cyclonedx-cli, for a second check of each list')
    a.add_argument('--older', action='store_true', help='newer: also the lists of older versions that another version of the program made')
    a.add_argument('--matrix', type=pathlib.Path, help='newer: add the result to this file, as "due=" with JSON for GitHub')
    a.add_argument('--trace', action='store_true', help='show where an error comes from. This can show names out of a scanned project')
    return a.parse_intermixed_args(given)


def main():
    global TRACE
    a = words()
    TRACE = a.trace
    with tempfile.TemporaryDirectory(prefix='cbom-program-') as holder: return run(a, load(), pathlib.Path(holder))


def run(a, table, holder):
    tool, loaded = table['tool'], []
    def program():
        if not loaded: loaded.append(a.tool.resolve() if a.tool else released_program(tool, holder))
        return loaded[0]
    def write_front():
        got = gathered(table)
        for name, text in (('README.md', front(table, got)), ('INDEX.md', index(got))): (ROOT / name).write_text(text, encoding='utf-8')
    if a.command in ('one', 'take') and not a.what: raise Stop('name the project, or the folder')
    some = [project(table, a.what)] if a.what and a.command != 'take' else table['projects']
    if a.command == 'newer':
        due, failed, today = [], 0, datetime.datetime.now(datetime.timezone.utc).date()
        def search(p):
            try: return lacking(p, tool, today)
            except Exception as e: return e
        with concurrent.futures.ThreadPoolExecutor(8) as several: answers = list(several.map(search, some))
        for p, found in zip(some, answers):
            if isinstance(found, Exception): failed += 1; say(p['key'], found); continue
            if found: due.append({'key': p['key'], 'ref': found[1], 'list': p['key']}); print(f"{p['key']}: {found[0]}")
            for n, ref in enumerate(outdated(p, tool, found and found[1]) if a.older else (), 1):
                due.append({'key': p['key'], 'ref': ref, 'list': f"{p['key']}~{n}"}); print(f"{p['key']}: an older list again")
        print(f'{len(due)} to do, {failed} left out')
        # GitHub starts at most 256 jobs from one table. The rest comes the next night.
        if a.matrix:
            with open(a.matrix, 'a', encoding='utf-8') as f: f.write('due=' + json.dumps(due[:250]) + '\n')
        return 0
    if a.command == 'one':
        p = some[0]
        try:
            version = one(of_branch(p, a.ref), tool, program, a.out, a.ref)
            if a.out == LISTS: write_pages(p, tool, program); write_front()
        except Exception as e: say(p['key'], e); return 1
        print(f"{p['key']} {version}: the list is made and checked")
        return 0
    if a.command == 'take': take(table, pathlib.Path(a.what), program, a.also); return 0
    count = failed = 0
    for p in some:
        try:
            if a.command == 'pages': write_pages(p, tool, program)
            for folder, facts in lists(p['key']):
                count += len(read_lists(p, folder, facts, tool))
                if a.command == 'pages': continue
                for key, _, _ in files(p, facts):
                    valid(folder / f'{key}.cbom.json', program())
                    if a.also: second(a.also, folder / f'{key}.cbom.json')
        except Exception as e: failed += 1; say(p['key'], e)
    if a.command == 'pages': write_front()
    print(f"{count} lists of {len(some)} projects, {failed} with a fault")
    return 1 if failed else 0


if __name__ == '__main__':
    try: sys.exit(main())
    except Stop as e: sys.exit(f'stopped: {e}')
