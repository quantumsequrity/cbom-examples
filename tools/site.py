#!/usr/bin/env python3
"""site.py: makes the website of this library from the lists in it.

  python3 -I tools/site.py            write every page into the folder site/
  python3 -I tools/site.py FOLDER     write them into this folder

It reads the lists through library.py, so a list that does not pass the checks there stops the site. What does not come
from a list stands in tools/web/: the style sheet, the script of the search field, the icon, and a few words on what each
project is. Needs Python 3.12 or newer and nothing else. The same lists give the same files, byte for byte.

The names in a list are of other projects: a file name, a version or a name in a certificate can hold anything. So a text
becomes a part of a page in one place, safe(), which escapes it, and a page gets its address in one place, addresses(),
which leaves small letters, digits and hyphens."""
import argparse, collections, datetime, hashlib, html, importlib.util, json, pathlib, re, shutil, sys, urllib.parse

HERE = pathlib.Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('library', HERE / 'library.py')
L = importlib.util.module_from_spec(spec)
spec.loader.exec_module(L)

WEB = HERE / 'web'
HOME = 'https://quantumsequrity.github.io/cbom-examples/'
REPO = L.SITE + 'quantumsequrity/cbom-examples'
# The two forms in .github/ISSUE_TEMPLATE.
CHANGE, ADD = (f'{REPO}/issues/new?template={form}.yml' for form in ('change-a-list', 'add-a-project'))
COMPANY = 'https://quantumsequrity.com/'
LICENSE = 'https://www.apache.org/licenses/LICENSE-2.0'

# Nothing from another place, no script or style inside a page, and no text that becomes HTML in the script.
POLICY = ("default-src 'none'; script-src 'self'; style-src 'self'; img-src 'self'; connect-src 'self'; base-uri 'none'; "
          "form-action 'none'; require-trusted-types-for 'script'; trusted-types 'none'")


# ---------------------------------------------------------------- texts and addresses

class Html(str):
    """A piece of a page. Every other text is escaped before it gets into one."""
    def __add__(self, other): return Html(str.__add__(self, safe(other)))

    def __radd__(self, other): return safe(other) + self


def seen(text):
    """The text as a reader sees it. A character that is invisible, or that turns the direction, stands there as its number,
    as on the pages in the repository."""
    return ''.join(ch if ch.isascii() and ch.isprintable() or ch == '…' or L.straight(ch) else urllib.parse.quote(ch, safe='', errors='replace') for ch in str(text))


def safe(x): return x if isinstance(x, Html) else Html(html.escape(seen(x)))


def fill(form, *parts): return Html(form.format(*map(safe, parts)))


def join(parts, sign=''): return Html(safe(sign).join(map(safe, parts)))


def short(text, most=200):
    """A name of another project, cut when it is longer than a name should be."""
    text = str(text)
    return text if len(text) <= most else text[:most - 1] + '…'


def link(text, to, more=''): return fill('<a href="{}"{}>{}</a>', Html(html.escape(to)), Html(more), text)


def data(x):
    """Facts for a search engine. No text in them can end the element."""
    text = json.dumps(x, ensure_ascii=True, separators=(',', ':'))
    return Html('<script type="application/ld+json">' + text.replace('<', '\\u003c').replace('>', '\\u003e').replace('&', '\\u0026') + '</script>\n')


def digest(text, most=8): return hashlib.sha256(text.encode('utf-8', 'surrogatepass')).hexdigest()[:most]


def addresses(names):
    """NAMES holds how often each name counts. Gives the word for each one in an address. When two would get the same word,
    the one that counts more keeps it, and the other one gets a part of its SHA-256."""
    taken, out = set(), {}
    for name in sorted(names, key=lambda n: (-names[n], n)):
        word = re.sub('[^a-z0-9]+', '-', name.lower()).strip('-')
        if not word or len(word) > 60: word = f"{word[:60].strip('-')}-{digest(name)}".strip('-')
        while word in taken: word = f"{word[:60].strip('-')}-{digest(name + word)}"
        taken.add(word); out[name] = word
    return out


def many(n, word): return f"{n:,} {word if n == 1 else word[:-1] + 'ies' if word.endswith('y') else word + 's'}"


def listed(words, sign='and'):
    """a, b and c"""
    words = list(words)
    return ', '.join(words[:-1]) + (f' {sign} ' if words[:-1] else '') + words[-1] if words else ''


def size(n): return f'{n / 1e6:.1f} MB' if n >= 1e6 else f'{max(1, round(n / 1e3))} KB'


def day(iso): return L.day(datetime.date.fromisoformat(iso))


# ---------------------------------------------------------------- what stands in the lists

# Where an entry stands: the folder, the file, what comes behind it (the line), and the address on GitHub when there is one.
Place = collections.namedtuple('Place', 'folder file more to')

# What an algorithm is for, from the word for it in CycloneDX: in a table, and in a sentence.
KINDS = {'kem': ('key encapsulation', 'a key encapsulation mechanism'), 'combiner': ('hybrid key encapsulation', 'a hybrid of a classical and a post-quantum algorithm'), 'key-agree': ('key agreement', 'an algorithm for key agreement'),
         'signature': ('signature', 'a signature algorithm'), 'pke': ('public-key encryption', 'an algorithm for public-key encryption'), 'ae': ('authenticated encryption', 'a cipher for authenticated encryption'),
         'block-cipher': ('block cipher', 'a block cipher'), 'stream-cipher': ('stream cipher', 'a stream cipher'), 'key-wrap': ('key wrapping', 'a cipher for wrapping keys'), 'hash': ('hash function', 'a hash function'),
         'xof': ('hash function', 'a hash function with an output of any length'), 'mac': ('message authentication', 'a message authentication code'), 'kdf': ('key derivation', 'a key derivation function'), 'drbg': ('random numbers', 'a random number generator')}

# Who asks for ML-KEM means each size of it, and the hybrids too. Such a name gets a page with all of them.
FAMILIES = {'ML-KEM': r'(?i).*ML-?KEM.*', 'ML-DSA': r'(?i).*ML-?DSA.*', 'SLH-DSA': r'(?i).*SLH-?DSA.*', 'AES': r'AES-\d+', 'RSA': r'RSA-.+', 'DSA': r'DSA-\d+', 'ECDSA': r'ECDSA-.+',
            'EdDSA': r'Ed25519|Ed448', 'Argon2': r'Argon2(i|d|id)', 'BLAKE2': r'BLAKE2[bs].*', 'SHA3': r'SHA3-\d+', 'ElGamal': r'ElGamal-\d+'}

# The same for a library that has other names in the packages of a language, or a package for each language.
BRANDS = {'OpenSSL': r'OpenSSL \(vcpkg\)|openssl-(src|sys) .*|rust-openssl .*|pyOpenSSL .*|Ruby OpenSSL .*', 'Bouncy Castle': r'Bouncy Castle .+', 'AWS-LC': r'aws-lc-.+'}

# In an image: a file that a later layer replaces, and a program that is linked with a library but does not hold it.
NOT_THERE = re.compile(L.LATER.pattern + '|is linked with')

# A value that a variable sets, such as "$ssl_cipher" or args.ssl_ciphers, is code and no name of an algorithm.
FROM_A_VARIABLE = re.compile(r'Unknown \((?:.*\$.*|(?=\w*[._])[A-Za-z_]\w*(?:\.\w+)*)\)', re.S)
BY_A_VARIABLE = 'set by a variable at run time'

# A group for TLS. ECDHE with its curve stands only where a program or a settings file names its groups, and so do those beside it.
GROUP = re.compile(r'(?i)ECDHE-.+|x25519|x448|FFDHE-\d+|.*MLKEM.*')

# A library that the tool does not know has only the name of its file, and that says nothing alone.
ONLY_A_FILE = re.compile(r'\S+\.(?:so|a|dll|dylib)\S*')


def family(name, families=FAMILIES): return [of for of, form in families.items() if of != name and re.fullmatch(form, name, re.S)]


# Words that say nothing alone about the library that has them in its name.
COMMON = set('github golang google gopkg cloudflare smallstep minio apache microsoft crypto cryptography crypt security system library standard software browserify password client java fips hash hashes https with sslmate webcrypto'.split())


def akin(a, b):
    """Whether two libraries have a word in common, such as OpenSSL and pyOpenSSL, or begin alike, such as aws-lc-rs and aws-lc-sys."""
    a, b = (re.sub(r' \([^()]*\)$', '', x.lower()) for x in (a, b))
    begin = re.compile(r'(?:github\.com|golang\.org|gopkg\.in|software\.sslmate\.com|browserify-)')
    if a[:7] == b[:7] and not begin.match(a): return True
    one, two = ({w for w in re.findall(r'[a-z][a-z0-9]{3,}', x) if w not in COMMON} for x in (a, b))
    return any(x in y or y in x for x in one for y in two)


def place(facts, o, of=''):
    """One place, told as in library.py: a link to the line in a source, and the path inside a package or an image."""
    path, line, to = o['location'], int(o['line']) if o.get('line') else None, ''
    more = f':{line}' if line else ''
    if 'commit' not in facts:
        path, sign = L.WRAPPING.sub('', path, count=1), o.get('symbol') or ''
        more = more if line and '!/' not in path else f' ({short(sign)})' if re.match('[A-Z]+_', sign) else ''
    elif '!/' in path: more = ''
    else:
        path = (facts['folder'] + '/' if 'folder' in facts else '') + path
        if not path.startswith('/') and not {'.', '..'} & set(path.split('/')):
            to = f"{L.address(facts['repo'])}/blob/{facts['commit']}/{urllib.parse.quote(path, errors='replace')}{f'#L{line}' if line else ''}"
    outer, sign, inner = short(path, 300).partition('!/')
    folder, slash, file = outer.rpartition('/')
    return Place(of + folder + slash, file, sign + inner + more, to)


class Version:
    """One version of a project in the library, with what its page shows of it."""
    def __init__(self, p, folder, facts, tool):
        self.p, self.folder, self.facts, self.at = p, folder, facts, f"lists/{p['key']}/{folder.name}"
        self.source, self.image = 'commit' in facts, 'images' in facts
        self.docs = L.read_lists(p, folder, facts, tool)
        self.files = [(key, name, version, folder / f'{key}.cbom.json') for key, name, version in L.files(p, facts)]
        self.shown, self.date = L.version_shown(facts), facts['date'] if 'date' in facts else facts['images'][0]['date']
        page = folder / 'README.md'
        if page.is_symlink() or not page.is_file(): raise L.Stop('its page README.md is missing')
        self.page = page.read_text(encoding='utf-8')
        # What the page in the repository says on the limits of this list, word for word.
        def said(begin): return list(dict.fromkeys(re.findall(f'^{begin}(.*)$', self.page, re.M)))
        self.unseen, self.silent, self.reading = said('Not in this list yet: '), said('(?=Programs in it that name none )'), said('(?=The tables below have one row )')
        self.where = L.Places(p, facts)
        # What the tables of a source or a package leave out, and what only the file has, in the words of the library.
        # A value from a variable has a row of its own here, so that its code does not stand in the sentence.
        def told(doc): return {**doc, 'components': [{**c, 'name': L.CHOSEN} if FROM_A_VARIABLE.fullmatch(c['name']) else c for c in doc['components']]}
        self.aside = '' if self.image else L.on_the_tables(p, self.where, told(self.docs[p['key']])).replace('everything in it.', 'everything in the file.')
        self.entries = [(key, c) for key, doc in self.docs.items() for c in doc['components']]
        self.find_algorithms(); self.find_libraries()
        if not self.image: self.find_calls(); self.find_settings(); self.find_certificates()
        self.find_groups()

    def real(self, c):
        """The places of an entry that the tables show, and in an image those that no later layer replaces."""
        return [o for o in L.spots(c) if not NOT_THERE.search(o.get('additionalContext') or '')] if self.image else self.where.real(c)

    def places(self, entries):
        """Where these entries stand, each place once."""
        return list(dict.fromkeys(place(self.facts, o, f'{key}: ' if len(self.docs) > 1 else '') for key, c in entries for o in self.real(c)))

    def find_algorithms(self):
        """Name -> places, and for each name the rows of the index that it stands in, its kinds, and whether it is post-quantum."""
        entries = collections.defaultdict(list)
        self.rows, self.kinds, self.quantum = collections.defaultdict(dict), collections.defaultdict(set), set()
        for key, c in self.entries:
            what = L.label(c)
            if not what or what[0] != 'algorithm' or not self.real(c): continue
            name = short(what[1])
            entries[name].append((key, c))
            for row, _ in L.rows_of(c): self.rows[name][short(row)] = None
            self.kinds[name].add(c['cryptoProperties'].get('algorithmProperties', {}).get('primitive', 'unknown'))
            if L.after_quantum(c): self.quantum.add(name)
        self.algorithms = {name: self.places(entries[name]) for name in sorted(entries, key=lambda n: (n.lower(), n))}

    def find_libraries(self):
        """The rows of the table of libraries, and for each row of the index: versions and places. One that is only asked for counts when no file settles its version."""
        several, found = L.twins(*self.docs.values()), []
        for key, c in self.entries:
            what = L.label(c, several)
            if what and what[0] == 'library' and self.real(c): found.append((what, L.library_of(c), (key, c)))
        settled = {what[1] for what, _, _ in found if not what[3]}
        self.libraries = [(short(what[1]), short(what[2]), short(of[0]), self.places([entry])) for what, of, entry in sorted(found, key=lambda r: r[0][1].lower()) if not what[3] or what[1] not in settled]
        self.held = {}
        for name in sorted({of[0] for _, of, _ in found}):
            if ONLY_A_FILE.fullmatch(name): continue
            those = [(version, asked, entry) for _, (n, version, asked), entry in found if n == name]
            said = {v for v, asked, _ in those if not asked} or {v for v, _, _ in those}
            versions = sorted((short(v) for v in said if v and not any(re.match(re.escape(v) + '[.~+-]', w) for w in said)), key=L.natural)
            self.held[short(name)] = versions, self.places([entry for v, asked, entry in those if v in said])

    def find_calls(self):
        """The calls of a source whose algorithm is chosen at run time, and the values that a variable sets: call -> places."""
        found = [(o, FROM_A_VARIABLE.fullmatch(c['name'])) for _, c in self.entries if self.source and (c['name'] == L.CHOSEN or FROM_A_VARIABLE.fullmatch(c['name'])) for o in self.real(c) if o.get('symbol')]
        self.calls = collections.defaultdict(list)
        for o, variable in sorted(found, key=lambda x: (L.natural(x[0]['location']), x[0].get('line') or 0)):
            those, at = self.calls[BY_A_VARIABLE if variable else short(o['symbol'])], place(self.facts, o)
            if not variable or at not in those: those.append(at)

    def find_groups(self):
        """The groups for TLS that the list of a source shows. Where there are some, a program does not take those that its library offers."""
        those = [c for _, c in self.entries if self.source and L.kind(c) == 'algorithm' and GROUP.fullmatch(c['name']) and self.real(c)]
        asked = {a.get('ref') for _, c in self.entries if L.kind(c) == 'protocol' and self.real(c) for a in c['cryptoProperties'].get('protocolProperties', {}).get('relatedCryptographicAssets', []) if a.get('type') == 'keyExchange'}
        files = {o['location'] for c in those if c['name'].startswith('ECDHE-') for o in self.real(c)}
        self.groups = [name for name in sorted({short(c['name']) for c in those if c['bom-ref'] in asked or files & {o['location'] for o in self.real(c)}}, key=L.natural) if name in self.algorithms]

    def find_settings(self):
        """Settings of TLS and other protocols: (name with its versions, where it is set, places)."""
        at, same = collections.defaultdict(set), collections.defaultdict(list)
        for entry in self.entries:
            what = L.label(entry[1])
            if what and what[0] == 'protocol' and (places := self.places([entry])): at[tuple(places), what[1], what[3]].add(what[2])
        for (places, name, by), versions in at.items(): same[short(f"{name} {listed(sorted(filter(None, versions)))}".strip()), short(by)] += places
        self.settings = [(name, by, list(dict.fromkeys(places))) for (name, by), places in sorted(same.items(), key=lambda x: x[0])]

    def find_certificates(self):
        """The certificates in a package: (name, key, signed with, valid until, places)."""
        names, self.certificates = {c['bom-ref']: c['name'] for _, c in self.entries}, []
        for entry in self.entries:
            c = entry[1]
            if self.source or L.kind(c) != 'certificate' or not self.real(c): continue
            of = c['cryptoProperties']['certificateProperties']
            said = {a['type']: names.get(a['ref'], '') for a in of.get('relatedCryptographicAssets', []) if a.get('ref')}
            self.certificates.append((short(re.sub(r'.*\bCN=', '', c['name'])), short(said.get('publicKey', '').removesuffix(' public key')), short(said.get('algorithm', '')), short(of.get('notValidAfter', '')[:10]), self.places([entry])))
        self.certificates.sort()


class Project:
    """A row of the table of projects: the newest version, and those before it."""
    def __init__(self, p, about, versions):
        self.key, self.name, self.versions, self.new = p['key'], p['name'], versions, versions[0]
        self.about, *self.tls = about.get(p['key'], [p.get('about', ''), 'Go', 'OpenSSL'])
        self.source, self.address = self.new.source, f"projects/{p['key']}/"
        # Its page says little. It stays for readers, and a search engine is asked not to list it.
        self.thin = not self.new.algorithms
        images = len(self.new.docs)
        self.what = 'source' if self.source else (f'{images} container images' if images > 1 else 'container image') if self.new.image else p.get('what', 'the release package').removeprefix('the ')
        self.part = p.get('what', 'the source').removeprefix('the ')
        self.anchors = {name: 'in-' + word for name, word in addresses(dict.fromkeys(self.new.algorithms, 0)).items()}


class Topic:
    """An algorithm, a library, or a family of them, with a page of its own. FOUND: project -> name in the list -> places, or versions and places."""
    def __init__(self, sort, name): self.sort, self.name, self.found, self.kinds, self.quantum, self.members, self.named = sort, name, {}, set(), False, set(), set()

    def of(self, source): return {p: at for p, at in self.found.items() if p.source == source}

    @property
    def projects(self):
        """How many projects have it. One with a list of its source and one of its program is one project."""
        return len({p.new.facts['repo'] for p in self.found})


def by_name(projects): return sorted(projects, key=lambda p: (p.name.lower(), p.new.image, not p.source, p.key))


class Site:
    """Everything in the library, put in order for the pages."""
    def __init__(self, table, root=L.LISTS):
        about = json.loads((WEB / 'about.json').read_text(encoding='utf-8'))
        self.projects = []
        for p in table['projects']:
            try: versions = [Version(p, folder, facts, table['tool']) for folder, facts in L.lists(p['key'], root)]
            except L.Stop as e: raise L.Stop(f"{p['key']}: {e}")
            if versions: self.projects.append(Project(p, about, versions))
        if not self.projects: raise L.Stop('there is no list')
        self.projects = by_name(self.projects)
        self.tool = table['tool']['version']
        self.sources = sum(p.source for p in self.projects)
        self.inside = len(self.projects) - self.sources
        self.lists = sum(len(v.files) for p in self.projects for v in p.versions)
        self.repositories = len({p.new.facts['repo'] for p in self.projects})
        self.made = max(v.facts['made'] for p in self.projects for v in p.versions)
        self.algorithms, self.libraries = {}, {}
        self.quantum = Topic('post-quantum', 'post-quantum cryptography')
        for p in self.projects:
            v = p.new
            for name, places in v.algorithms.items():
                for row in v.rows[name]:
                    for topic in [row, *family(row)]:
                        t = self.algorithms.setdefault(topic, Topic('algorithms', topic))
                        t.found.setdefault(p, {})[name] = places
                        t.kinds |= v.kinds[name]; t.quantum |= name in v.quantum
                        if topic != row: t.members.add(row)
                        else: t.named.add(p.source)
                if name in v.quantum: self.quantum.found.setdefault(p, {})[name] = places
            for name, held in v.held.items():
                for topic in [name, *family(name, BRANDS)]:
                    t = self.libraries.setdefault(topic, Topic('libraries', topic))
                    t.found.setdefault(p, {})[name] = held
                    if topic != name: t.members.add(name)
                    else: t.named.add(p.source)
        for topics in (self.algorithms, self.libraries):
            words = addresses({name: t.projects for name, t in topics.items()})
            for name, t in topics.items(): t.address = f'{t.sort}/{words[name]}/'
        self.quantum.address = 'post-quantum/'
        self.static = {name: (WEB / name).read_bytes() for name in ('style.css', 'search.js', 'icon.svg')}
        self.static['search.json'] = search_index(self)
        self.stamp = {name: hashlib.sha256(content).hexdigest()[:10] for name, content in self.static.items()}


# ---------------------------------------------------------------- parts of a page

class Page:
    """One page: where it is, and how it leads to the others."""
    def __init__(self, site, at): self.site, self.at, self.up = site, at, urllib.parse.urlsplit(HOME).path if at.endswith('.html') else '../' * at.count('/')

    def to(self, at): return self.up + at or './'

    def file(self, name): return f'{self.up}{name}?{self.site.stamp[name]}'

    def project(self, p, more=''): return link(p.name, self.to(p.address) + more)

    def topic(self, t, text=None): return link(text or t.name, self.to(t.address))

    def algorithm(self, v, name): return self.topic(self.site.algorithms[next(iter(v.rows[name]))], name)


def files(places, lines=12):
    """Places, file by file: the folder is quiet, the file and its lines stand out."""
    by = {}
    for x in sorted(places, key=lambda x: (L.natural(x.folder + x.file), L.natural(x.more))): by.setdefault((x.folder, x.file), []).append(x)
    def one(x, text): return link(text, x.to) if x.to else text
    return [fill('<span>{}{}{}</span>', one(those[0], fill('<i>{}</i><b>{}{}</b>', folder, file, those[0].more) if folder else fill('<b>{}{}</b>', file, those[0].more)),
                 join(fill(' {}', one(x, fill('<b>{}</b>', x.more.strip()))) for x in those[1:lines]), f' and {len(those) - lines} more' if len(those) > lines else '') for (folder, file), those in by.items()]


def cell(places, more='', most=3, all_=60):
    """The places of a row: the beginning, and the rest after a click, or behind the link MORE."""
    those = files(places)
    if len(those) <= most + 2: most = len(those)
    out, rest = join(those[:most]), those[most:]
    if not rest: return fill('<div class="at">{}</div>', out)
    if more: return fill('<div class="at">{}{}</div>', out, link(f'and {many(len(rest), "more file")}', more, ' class="more"'))
    last = fill('<span>The other {} stand in the CycloneDX file.</span>', len(rest) - all_) if len(rest) > all_ else ''
    return fill('<div class="at">{}</div><details><summary>and {}</summary><div class="at">{}{}</div></details>', out, many(len(rest), 'more file'), join(rest[:all_]), last)


def table(head, groups, sort=''):
    """HEAD holds (title, class) of each column. A group is the rows of one thing, (id, rows), and its first cell stands for all of them.
    A cell is its content, or (content, how many rows it stands for)."""
    def row(cells, first):
        out = []
        for n, (c, (_, kind)) in enumerate(zip(cells, head if first else head[len(head) - len(cells):])):
            c, rows = c if isinstance(c, tuple) else (c, 1)
            word = 'th' if first and not n else 'td'
            scope = Html(f' scope="row{"group" if rows > 1 else ""}"' if word == 'th' else '')
            named = fill(' data-is="{}"', head[n][0]) if first and set(kind.split()) & {'c', 'd', 'h', 'v'} else ''
            out.append(fill('<{} class="{}"{}{}{}>{}</{}>', word, kind, scope, Html(f' rowspan="{rows}"' if rows > 1 else ''), named, c, word))
        return fill('<tr>{}</tr>', join(out))
    body = join((fill('<tbody{}>{}</tbody>\n', fill(' id="{}"', at) if at else Html(''), join(row(cells, not n) for n, cells in enumerate(rows))) for at, rows in groups))
    return fill('<table class="{}">\n<thead><tr>{}</tr></thead>\n{}</table>\n', sort, join(fill('<th scope="col" class="{}">{}</th>', kind, title) for title, kind in head), body)


def section(at, title, content, n=None, word=''):
    """A part of a page with its heading, and a sentence below it, or two that stand side by side."""
    if isinstance(word, tuple): word = fill('<div class="pair">\n{}</div>\n', join(paragraph(w, 'note') for w in word))
    elif word: word = paragraph(word, 'note long' if len(word) > 300 else 'note')
    return fill('<section id="{}">\n<h2>{}{}</h2>\n{}{}</section>\n', at, title, fill(' <span>{}</span>', f'{n:,}') if n is not None else '', word, content)


MARKS = re.compile(r'`([^`]*)`|\[([^\[\]]*)\]\((https://github\.com/[^\s()<>"]*)\)|<br>')


def inline(text, known=None):
    """A cell or a sentence that library.py has written for GitHub. The names in it are of other projects: a link to GitHub stays a link, and all the rest is text."""
    out, at = [], 0
    def words(part):
        part = html.unescape(part)
        t = known and known(re.sub(r' \(.*\)$', '', part.removeprefix('linked with ').strip()))
        return link(part, t) if t else part
    for m in MARKS.finditer(text):
        if m.start() > at: out.append(words(text[at:m.start()]))
        if m[1] is not None:
            # The folder of a path is quiet. "Unknown (Salsa20/12)" is a name and no path.
            folder, slash, file = m[1].rpartition('/') if not m[1].startswith('Unknown (') else ('', '', m[1])
            out.append(fill('<code><i>{}</i><wbr>{}</code>', folder + slash, file) if folder and file else fill('<code>{}</code>', m[1]))
        elif m[2] is not None:
            folder, slash, file = html.unescape(m[2]).rpartition('/')
            out.append(link(fill('<i>{}</i>{}', folder + slash, file) if slash else file, m[3], ' class="to"'))
        else: out.append(Html('<br>'))
        at = m.end()
    if text[at:]: out.append(words(text[at:]))
    return join(out)


def marked(text, classes, known=None):
    """A part of a page of the repository: its tables, its sentences and its commands. CLASSES gives the class of a column by its title."""
    out = []
    for block in re.split(r'\n{2,}', text.strip('\n')):
        rows = block.split('\n')
        if rows[0].startswith('|'):
            head, *body = [[c.strip() for c in re.split(r'(?<!\\)\|', r)[1:-1]] for r in rows if not re.fullmatch(r'[|-]+', r)]
            kinds = [(title, classes.get(title, 'w')) for title in head]
            out.append(table(kinds, [('', [[inline(c, known if title == 'Library' else None) for c, (title, _) in zip(cells, kinds)]]) for cells in body], 'read'))
        elif rows[0].startswith('```'): out.append(commands(rows[1:-1]))
        else: out.append(paragraph(inline(block.replace('\n', ' ')), 'note'))
    return join(out)


def commands(rows):
    """Commands to copy, one in each row. An option such as --output is not cut at its hyphens."""
    def words(row): return join(fill('<b>{}</b>', x) if x.startswith('--') else x for x in re.split(r'(?<= )(?=--)|(?<=\S)(?= )', row))
    return fill('<pre tabindex="0"><code>{}</code></pre>\n', join(fill('<span>{}\n</span>', words(row)) for row in rows))


def search(page, large=False):
    """The search field. It stays hidden without JavaScript."""
    return fill('<form class="find{}" role="search" data-index="{}">\n<label for="find">{}</label>\n<input id="find" type="search" placeholder="{}" autocomplete="off" autocapitalize="off" spellcheck="false" maxlength="100">\n'
                '<div class="found" hidden><p role="status"></p><ul></ul></div>\n</form>\n', ' large' if large else '', Html(page.file('search.json')), 'Find a project, an algorithm or a library', 'Project, algorithm or library')


FRAME = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{}</title>
<meta name="description" content="{}">
{}<meta property="og:type" content="website">
<meta property="og:site_name" content="CBOM examples">
<meta property="og:title" content="{}">
<meta property="og:description" content="{}">
<link rel="icon" href="{}" type="image/svg+xml">
<link rel="stylesheet" href="{}">
<script src="{}" defer></script>
{}</head>
<body>
<a class="skip" href="#main">To the content</a>
<header>
<a class="brand" href="{}"><span></span>CBOM examples</a>
<nav aria-label="Site">{}</nav>
{}</header>
<main id="main">
{}</main>
<footer>
{}{}</footer>
</body>
</html>
"""


def frame(page, title, description, main, facts=None, home=False, thin=False, of=''):
    """A whole page around its content. A search engine is asked not to list one that is THIN. OF is the folder of the list that the page shows."""
    address = HOME + page.at
    if page.at.endswith('.html'): where = Html('<meta name="robots" content="noindex">\n')
    else: where = fill('<link rel="canonical" href="{}">\n<meta property="og:url" content="{}">\n', Html(address), Html(address))
    if thin: where += Html('<meta name="robots" content="noindex">\n')
    ways = [('Projects', ''), ('Algorithms', 'algorithms/'), ('Post-quantum', 'post-quantum/'), ('Libraries', 'libraries/')]
    ways = join(link(name, page.to(at), ' aria-current="page"' if at == page.at else '') for name, at in ways)
    return fill(FRAME, POLICY, title, description, where, title, description, Html(page.file('icon.svg')), Html(page.file('style.css')), Html(page.file('search.js')), data(facts) if facts else '',
                Html(page.to('')), ways, '' if home else search(page), main, paragraph(fill('The projects did not make or check these files. You maintain one of them and want its page changed or taken away? Then {}.', link('tell us in an issue', CHANGE + (f'&page={urllib.parse.quote(on_github(of), safe="")}' if of else '')))),
                paragraph(fill('Lists and pages by {}, under the {}. They are made with {} and kept in {}. This site sets no cookies and counts no visitors.', link('Quantum Sequrity', COMPANY), link('Apache License 2.0', REPO + '/blob/main/LICENSE'), TOOL_LINK, link('a repository on GitHub', REPO))))


def on_github(at): return f'{REPO}/tree/main/{urllib.parse.quote(at)}'


def ask(question, answer, facts, words, more=Html(), below=Html()):
    """The top of a page: the question that it answers, the answer with its facts, and what a reader has to know about them.
    A fact is (its name, the part of the page with all of it, the content)."""
    facts = join(fill('<div><dt>{}</dt><dd>{}</dd></div>\n', link(name, '#' + at) if at else name, content) for name, at, content in facts if content)
    return fill('<div class="ask">\n<h1>{}</h1>\n<div class="a"><p class="answer">{}</p>\n{}{}</div>\n<div class="q">{}{}</div>\n</div>\n',
                question, answer, fill('<dl>\n{}</dl>\n', facts) if facts else '', more, join(paragraph(w) for w in words if w), below)


def kept(text):
    """A sentence of ours in which a short bracket stays in one line with the word before it, such as OpenSSL (from 3.5 on)."""
    return Html(re.sub(r'(?:[\w.-]+ )?\([^()]{1,16}\)', lambda m: m[0].replace(' ', '&nbsp;'), safe(text)))


ONE = re.compile(r'(?<=\d) (?=(?:January|February|March|April|May|June|July|August|September|October|November|December) \d{4})|(?<=\bFIPS) (?=\d)')


def tied(text):
    """The same words, and the last three of them in one line: a text does not end with a word alone. A day stays with its month, and FIPS with its number."""
    parts = re.split(r'(<[^>]*>| )', ONE.sub('&nbsp;', safe(text)))
    gaps = [n for n, part in enumerate(parts) if part == ' '][-2:]
    # What is long, or holds a box of its own, may still break there.
    if sum(len(html.unescape(part)) for part in parts[gaps[0]:] if not part.startswith('<')) < 27 if gaps else False:
        for n in gaps: parts[n] = '&nbsp;'
    return Html(''.join(parts))


def paragraph(text, kind=''): return fill('<p{}>{}</p>\n', fill(' class="{}"', kind) if kind else Html(), tied(text))


def row_of(items, last=''):
    """a, b, c: a line ends behind a comma, and not inside a name."""
    items = list(items)
    return join((fill('<span class="k">{}{}</span>', x, ',' if n < len(items) - 1 else '') for n, x in enumerate(items)), ' ') + last


def counted(page, topics, count=lambda t: t.projects):
    """Names with how many projects have each: a (12 projects), b (3)"""
    return row_of(fill('{} <i>({}{})</i>', page.topic(t), count(t), '' if n else ' project' if count(t) == 1 else ' projects') for n, t in enumerate(topics))


def few(links, most, more):
    """Names in one row: a, b, c and 7 more. MORE is where the others stand."""
    links = list(links)
    if len(links) <= most + 2: return row_of(links)
    return row_of(links[:most], fill(' and {}', link(f'{len(links) - most} more', more)))


def breakable(name):
    """A long name in a headline: it may go on in the next line behind a slash or a dot."""
    return safe(name) if len(name) < 25 else join(re.split(r'(?<=[/@._:-])(?=.)', seen(name)), Html('<wbr>'))


TOOL_LINK = link('qnsqy-cbom', L.TOOL, ' class="k"')

# What offers X25519MLKEM768 for TLS when a program sets no groups of its own: see the release notes of Go 1.24 and OpenSSL 3.5, and for Java JEP 527 (27) and JDK-8314323 (25.0.5).
# The page of a project names what fits its language, from web/about.json, and Go and OpenSSL when nothing stands there.
BY_ITSELF = {'Go': 'Go (from 1.24 on)', 'OpenSSL': 'OpenSSL (from 3.5 on)', 'Java': 'Java (27, and 25 from 25.0.5 on)'}


def by_itself(names): return f'{listed(BY_ITSELF[x] for x in names)} {"offers" if len(names) == 1 else "offer"} X25519MLKEM768 for TLS when no list of groups is set.'


# A library that carries the name of a post-quantum algorithm.
AFTER = re.compile(r'(?i)ml-?kem|ml-?dsa|slh-?dsa|kyber|dilithium|sphincs|x-?wing')


def none_named(p, brings=(), groups=()):
    """What a page says when a list names no post-quantum algorithm. It speaks of the list alone, because a source can name what its list does not have.
    BRINGS: libraries that carry such a name. GROUPS: what the list shows for TLS, and then nothing is said on what a library offers."""
    several = len(p.new.files) > 1
    first = f'The {"lists name" if several else "list names"} ' + (fill('no such algorithm, but {}: {}.', 'a library' if len(brings) == 1 else 'libraries', row_of(brings)) if brings else 'none.')
    rest = 'The source can still name one' if p.source else f'The {p.what.split()[-1]} can still hold one'
    if groups: return fill('{} For TLS it shows these groups: {}. {}.', first, row_of(groups), rest)
    return fill('{} {}', first, kept(f'{rest}{", and " + by_itself(p.tls) if p.tls and not brings else "."}'))


# What the lists cannot say. The beginning of the first sentence stands in library.py too, and its second half speaks of these three names.
GOES_TOO = kept(by_itself(BY_ITSELF))
MISSING = kept(L.MISSING[:L.MISSING.index('Go (from')]) + GOES_TOO
IN_TLS = ('ML-KEM', 'ML-KEM-768', 'X25519MLKEM768')
COUNTS = 'The newest list of each project counts, without tests, examples and documentation.'
WITHOUT = 'A name in the code does not say what it is used for, or that it ever runs.'
# For a library in a package or an image: what the lists hold, and where the rest stands.
def of_openssl(lists): return fill('The {} OpenSSL and its version. What a version brings stands in the {}, such as X25519, Ed25519 and TLS 1.3, and from 3.5 on ML-KEM, ML-DSA and SLH-DSA.', lists, link('release notes of OpenSSL', 'https://github.com/openssl/openssl/blob/master/NEWS.md'))
OPENSSL = of_openssl('lists name')
MODULES = 'Of the modules in a Go program, the list names those that have a release, and one main version of each. The go.mod of the program names all of them.'


# ---------------------------------------------------------------- the pages

MAKER = {'@type': 'Organization', 'name': 'Quantum Sequrity', 'url': COMPANY}
SCAN = 'npx qnsqy-cbom scan . --output cbom.json'


def start(site):
    page, n = Page(site, ''), many(site.repositories, 'open-source project')
    examples = [page.project(p) for p in site.projects if p.key in ('keycloak', 'postgresql')]
    examples += [page.topic(t) for t in (site.algorithms.get('ML-KEM'), site.algorithms.get('SHA-1'), site.libraries.get('OpenSSL')) if t]
    def row(p):
        v = p.new
        names = join((page.algorithm(v, name) for name in sorted(v.quantum, key=L.natural)), ', ')
        if names and not p.source: names = fill('<i>in the {}:</i> {}', p.what.split()[-1], names)
        version = f"{v.facts['branch']} {v.facts['commit'][:7]}" if 'branch' in v.facts else v.facts['version']
        return '', [[page.project(p) if p.source else fill('{}<small>{}</small>', page.project(p), p.what), p.about, version, moment(v.date), f'{len(v.algorithms):,}', names]]
    head = [('Project', 'n'), ('What it is', 'w'), ('Version', 'v'), ('Its date', 'd'), ('Algorithms', 'c'), ('Post-quantum names in the list', 'q')]
    rows = collections.Counter(p.new.facts['repo'] for p in site.projects)
    twice = sorted({p.name for p in site.projects if rows[p.new.facts['repo']] > 1}, key=str.lower)
    ways = [('Load it into OWASP Dependency-Track 5', '/blob/main/docs/DEPENDENCY-TRACK.md'), ('Make one in a GitLab pipeline', '/blob/main/docs/GITLAB.md'), ('Keep it beside an image in Harbor', '/blob/main/docs/HARBOR.md'),
            ('Test how a program matches names of algorithms', '/tree/main/names'), ('See SSH keys, a certificate and settings in a list', '/tree/main/ssh')]
    about = ['Each list was made from the public source, package or container image of the project, with the command on its page.',
             'A place in a source is a file with its line. In a package or an image it can be the file alone.',
             'A name in a list is a fact and no verdict. It does not say what an algorithm is used for. And what a list does not name can still be in the project.',
             'The page of a source leaves out places such as tests, examples and documentation, and says which. The file holds them.',
             'The number of algorithms counts every size and mode. In a package or an image it also counts what the libraries inside bring.',
             'Left out are findings, private keys, keystores, password hashes, signatures, switched-off checks, mail addresses and what a certificate marks as the name of a person. You see them when you run the tool yourself.',
             fill('An open-source project is missing here? {}.', link('Tell us its address', ADD))]
    main = ask(fill('Which cryptography does an {} project use?', Html('<span class="k">open-source</span>')), f'Look it up in {many(site.lists, "list")}, with file and line.', [],
               [f'This library holds lists of the cryptography inside {n}: algorithms, certificates, public keys, TLS settings and libraries, each with its place in the code. Such a list is called a Cryptography Bill of Materials (CBOM).'],
               search(page, True) + fill('<p class="examples">For example: {}</p>\n<noscript><p>The search field needs JavaScript. Without it, all projects stand below, and there are pages with {} and {}.</p></noscript>\n',
                                         join(examples, ' '), link('all algorithms', page.to('algorithms/')), link('all libraries', page.to('libraries/')))) \
        + section('projects', 'All projects', table(head, map(row, site.projects), 'all'), site.repositories, ('Each row shows the newest list of the source, or of what stands below the name.' + (f' {listed(twice)} {"has" if len(twice) == 1 else "have"} two rows.' if twice else ''), fill('An empty field at the end says that the list names none. The source can still name one, and {}', GOES_TOO))) \
        + fill('<div class="end">\n<section id="about"><h2>About these files</h2>\n<ul>{}</ul></section>\n<section id="use"><h2>Use a list</h2>\n{}<ul>{}</ul></section>\n'
               '<section id="own"><h2>Make a list of your own project</h2>\n{}{}</section>\n</div>\n',
               join(fill('<li>{}</li>\n', tied(words)) for words in about if words), paragraph('Each file is JSON in the form of CycloneDX 1.7.'), join(fill('<li>{}</li>\n', link(tied(words), REPO + at)) for words, at in ways),
               paragraph(fill('With {}. It is open source {} and works fully offline, on Linux, macOS and Windows:', TOOL_LINK, Html('<span class="k">(Apache-2.0)</span>'))), commands([SCAN]))
    facts = {'@context': 'https://schema.org', '@type': 'DataCatalog', 'name': 'CBOM examples', 'url': HOME, 'license': LICENSE, 'creator': MAKER,
             'description': f'{many(site.lists, "list")} of the cryptography inside {n}, each entry with its place in the code, in the form of CycloneDX 1.7.'}
    return frame(page, f'CBOM examples: the cryptography inside {n}', f'Which cryptography does an open-source project use? {many(site.lists, "list")} from {n} with algorithms, certificates, TLS settings and libraries, by file and line. Find who names ML-KEM, AES or OpenSSL.', main, facts, True)


def moment(iso): return fill('<time datetime="{}">{}</time>', iso, iso)


def base(facts):
    """What a list was made from: the words, and the address on GitHub."""
    at = L.address(facts['repo'])
    if 'commit' in facts: return f"{'branch ' + facts['branch'] if 'branch' in facts else 'tag ' + facts['tag']} of {facts['repo']}", f"{at}/tree/{facts['commit']}"
    return f"{facts['package'] if 'package' in facts else 'tag ' + facts['tag']} of {facts['repo']}", f"{at}/releases/tag/{urllib.parse.quote(facts['tag'])}"


def by_weight(v):
    """The names in a version, those after the quantum computer in front, and then those with the most places."""
    return sorted(v.algorithms, key=lambda n: (n not in v.quantum, -len(v.algorithms[n]), L.natural(n)))


def dataset(p, v, key, name, version, file):
    """One list in the words of schema.org, so that a search for data finds it."""
    names, at = by_weight(v), HOME + urllib.parse.quote(f'{v.at}/{key}.cbom.json')
    return {'@context': 'https://schema.org', '@type': 'Dataset', '@id': at, 'name': f'{name} {version}: Cryptography Bill of Materials (CBOM)',
            'description': f'The cryptography in the {p.what} of {name} {version}{", " + p.about if p.about else ""}: ' + (f'{many(len(names), "algorithm")}, among them {listed(names[:6])}, each with its place' if len(names) > 6 else f'{listed(names)}, each with its place' if names else 'no algorithm') + ', as a CycloneDX 1.7 file in JSON.',
            'url': HOME + p.address, 'version': version, 'license': LICENSE, 'creator': MAKER, 'isAccessibleForFree': True, 'datePublished': v.facts['made'], 'isBasedOn': base(v.facts)[1],
            'keywords': ['CBOM', 'cryptography', 'CycloneDX', name, *names[:20]], 'includedInDataCatalog': {'@type': 'DataCatalog', 'name': 'CBOM examples', 'url': HOME},
            'distribution': [{'@type': 'DataDownload', 'encodingFormat': 'application/vnd.cyclonedx+json', 'contentUrl': at, 'contentSize': size(file.stat().st_size)}]}


# The columns of the tables that library.py writes, by their title.
READ = {'': 'n', 'File': 'f', 'Before': 'h', 'Now': 'h', 'Library': 'w', 'Version': 'v', 'Algorithms': 'c', 'Certificates': 'c', 'Other public keys': 'c'}


def project(site, p):
    page, v = Page(site, p.address), p.new
    facts, count, several = v.facts, len(v.algorithms), len(v.files) > 1
    def known(name): return page.to(site.libraries[name].address) if name in site.libraries else ''
    def rows(content): return [('', [r]) for r in content]
    # The parts of the page: (place, title, content, number, sentence).
    parts = []
    if v.image:
        for key, name, _, _ in v.files:
            text = L.image_tables(v.docs[key], '##')
            for title, content in re.findall(r'^## (.*)\n([\s\S]*?)(?=^## |\Z)', text.replace(L.UNSEEN, '').replace(L.MODULES, ''), re.M):
                at = title.split()[0].lower()
                parts.append((f'{key}-{at}' if several else at, f'{title} in {name}' if several else title, marked(content, READ, known), None, ''))
    else:
        # The more names, the fewer files stand behind a click for each of them: the page of a very big project stays below a megabyte.
        most = max(12, min(60, 2400 // max(1, count)))
        names = [(p.anchors[name], [[page.algorithm(v, name), f'{len(places):,}', cell(places, all_=most)]]) for name, places in v.algorithms.items()]
        parts.append(('algorithms', 'Algorithms', table([('Algorithm', 'n'), ('Places', 'c'), ('Where', 'p')], names, 'where'), count, 'A name leads to the other projects that have it.'))
        if v.certificates: parts.append(('certificates', 'Certificates', table([('Name', 'n'), ('Key', 'v'), ('Signed with', 'v'), ('Valid until', 'd'), ('Where', 'p')], rows([*c[:4], cell(c[4])] for c in v.certificates), 'where'), len(v.certificates), ''))
        if v.settings:
            title = 'TLS settings' if all(name.startswith('TLS') for name, _, _ in v.settings) else 'Settings of TLS and other protocols'
            parts.append(('settings', title, table([('Protocol', 'n'), ('Set in', 'v'), ('Where', 'p')], rows([name, by, cell(places)] for name, by, places in v.settings), 'where'), None, ''))
        if v.libraries: parts.append(('libraries', 'Libraries of cryptography', table([('Library', 'n'), ('Version', 'v'), ('Where', 'p')], rows([link(name, known(of)) if known(of) else name, version, cell(places)] for name, version, of, places in v.libraries), 'where'), None, ''))
        if v.calls:
            parts.append(('calls', 'Chosen at run time', table([('Call', 'n'), ('Places', 'c'), ('Where', 'p')], rows([call if call == BY_A_VARIABLE else fill('<code>{}</code>', call), f'{len(places):,}', cell(places)] for call, places in v.calls.items()), 'where'), None,
                          'Which algorithm is used here is settled while the program runs. Most often it comes from a variable, a setting or a key. In the file these places stand under "Unknown (chosen at run time)"' + (', and a value from a variable under "Unknown" with its code.' if BY_A_VARIABLE in v.calls else '.')))
    first = parts[0][0]
    # How to read the table of an image stands above it.
    if v.reading: parts[0] = (*parts[0][:4], inline(v.reading[0].replace('the tool found algorithms in the file but not whose they are: it is', 'the file does not say whose algorithms it holds: it is')))
    if m := re.search(r'^## (What changed since .*)\n([\s\S]*?)(?=^## |^See \[about)', v.page, re.M):
        # The command at its end is for somebody who has the folders of the repository. And here the tables do not stand below it.
        parts.append(('changes', html.unescape(m[1]), marked(re.sub(r' The whole comparison:\n\n```\n.*\n```', '', m[2]).replace('What the tables below leave out', 'What the tables leave out'), READ), None, ''))
    def version(x):
        words, at = base(x.facts)
        hold = 'commit ' + x.facts['commit'] if x.source else join((fill('{}<br>sha256:{}', i['image'], i['sha256']) for i in x.facts['images']), Html('<br>')) if x.image else 'SHA-256 ' + x.facts['sha256']
        return [fill('{}<small>{}</small>', x.shown, link('Page on GitHub', on_github(x.at))), fill('{}<br><code>{}</code>', link(words, at), hold), moment(x.date), moment(x.facts['made']),
                join((fill('{} ({})', link(f'{key}.cbom.json', page.to(urllib.parse.quote(f'{x.at}/{key}.cbom.json')), ' download'), size(file.stat().st_size)) for key, _, _, file in x.files), Html('<br>'))]
    parts.append(('versions', 'Versions in this library', table([('Version', 'n'), ('Made from', 'p'), ('Its date', 'd'), ('List made', 'd'), ('CycloneDX file', 'g')], rows(map(version, p.versions)), 'versions'), None, ''))
    make = re.search(r'^Make it yourself:\n\n```\n(.*?)\n```$', v.page, re.M | re.S)
    if make: parts.append(('make', 'Make the same list', commands(make[1].split('\n')), None, fill('{} is open source and works offline. The command with its name makes the list, and those before it fetch what it reads.', TOOL_LINK)))
    # The question and its answer.
    said = f'{many(count, "algorithm") if count else "no algorithm"}{" and " + many(len(v.held), "library") if v.held else ""}'
    said = f'{"lists name" if several else "list names"} {said}'
    question, answer = f'Which cryptography does {p.name} use?' if v.source else f'Which cryptography is in the {re.sub("^[0-9]+ ", "", p.what)} of {p.name}?', f'Its {said}.'
    after = row_of(page.algorithm(v, name) for name in sorted(v.quantum, key=L.natural))
    def lead(name): return link(name, '#' + p.anchors[name]) if not v.image else page.algorithm(v, name)
    def holding(name, versions):
        """A library with every version of it. Whoever looks for one of them must not take another one for all."""
        text = f"{name} {listed(versions if len(versions) < 8 else [*versions[:6], f'{len(versions) - 6} more'])}".strip()
        return link(text, known(name)) if known(name) else text
    # An algorithm that only the name of a library tells is not told as missing, and no page says that a source names none.
    brings = [holding(name, versions) for name, (versions, _) in v.held.items() if AFTER.search(name)]
    after = after or none_named(p, brings, [lead(name) for name in v.groups])
    calls = sum(map(len, v.calls.values())) if v.source else 0
    # The page in the repository tells where the list of a program ends. This one tells what it holds, and where the rest stands.
    holds = [x for x, sign in ((of_openssl('lists name' if several else 'list names'), 'OpenSSL brings'), (MODULES, 'module of a Go program')) if any(sign in y for y in v.unseen)]
    silent = [re.sub(r'^Programs in it that name none of their cryptographic functions: (\d+)\. .*$', r'Programs in it that do not name their cryptographic functions: \1. Of those the list has the algorithms with fixed numbers of their own, such as SHA-256. The rest stands in the source.', x) for x in v.silent]
    settings = [] if v.image else list(dict.fromkeys(name for name, _, _ in v.settings))
    settings = [name for name in settings if re.search(r'\d', name)] or [f'{listed(settings)}, without a version' for _ in settings[:1]]
    files = join((fill('<p>{} <span class="k">{}</span></p>\n', link(fill('Download {}', f'{key}.cbom.json'), page.to(urllib.parse.quote(f'{v.at}/{key}.cbom.json')), ' class="button" download'), size(file.stat().st_size)) for key, _, _, file in v.files))
    ways = [('Page on GitHub', on_github(v.at)), *([('Make the same list', '#make')] if make else []), *([('What changed', '#changes')] if m else []), *([(many(len(p.versions), 'version'), '#versions')] if len(p.versions) > 1 else [])]
    fact = [('Algorithms', first if v.image else 'algorithms', few(map(lead, by_weight(v) if v.image else v.algorithms), 14 if v.image else 80, '#' + first)),
            ('Post-quantum', '', after),
            ('Libraries', first if v.image else 'libraries' if v.held else '', few((holding(name, versions) for name, (versions, _) in v.held.items()), 12, '#' + (first if v.image else 'libraries')) if v.held else f'The list names none. It takes them from files such as go.mod and Cargo.lock, and {p.name} can still link with one.' if v.source else 'The list names none. One can still be inside.'),
            ('Protocols', 'settings', row_of(settings) if not v.image else ''),
            ('Run time', 'calls', f'The list has {many(calls, "place")} where the source chooses the algorithm while it runs.' if calls else ''),
            ('About this list' if not several else 'About these lists', '', join(map(paragraph, holds)))]
    words = [f'{p.name} {v.shown}{": " + p.about if p.about else ""}. Read from its {p.part if v.source else p.what} on {day(facts["made"])}. ' + (f'The list holds what the tool found, so something that is missing here can still be in {p.name}.' if v.source else f'Everything inside counts, libraries included. {p.name} may use a part of it.' if v.image else ''), inline(v.aside), *silent]
    main = ask(question, answer, fact, words, below=files + fill('<p class="ways">{}</p>\n', join((link(words, to) for words, to in ways), ' '))) + join(section(at, title, content, n, word) for at, title, content, n, word in parts)
    top = by_weight(v)
    names = f', {"among them " if count > 5 else ""}{listed(top[:5])}, {"each with file and line" if v.source else "with the files that hold them"}' if count else ''
    description = f'{p.name} {v.shown}{", " + p.about if p.about else ""}: its {said}{names}. The CBOM to download, in CycloneDX 1.7.'
    return frame(page, f'{question} CBOM of {v.shown}', description, main, [dataset(p, x, *file) for x in p.versions for file in x.files], thin=p.thin, of=v.at)


def who(page, found, alone):
    """The projects that have something. FOUND: project -> full name -> places. ALONE: the name that says nothing new on this page."""
    groups, plain = [], all(list(names) == [alone] for names in found.values())
    for p in by_name(found):
        names = sorted(found[p], key=lambda n: (n.lower(), n))
        rows = [[*([] if plain else [page.algorithm(p.new, name)]), cell(found[p][name], page.to(p.address) + ('#' + p.anchors[name] if not p.new.image else ''))] for name in names]
        groups.append((f'in-{p.key}', [[(holder(page, p), len(rows)), *rows[0]], *rows[1:]]))
    return table([('Project', 'n'), *([] if plain else [('Name in the list', 'b')]), ('Where', 'p')], groups, 'who')


def holder(page, p): return fill('{}<small>{}</small>', page.project(p), p.new.shown if p.source else f'{p.new.shown}, {p.what}')


def holders(page, t):
    """The two tables of a page on an algorithm: sources, and packages and images. They are two different things."""
    out = Html()
    if t.of(True): out += section('source', 'In the source', who(page, t.of(True), t.name), len(t.of(True)))
    if t.of(False): out += section('inside', 'In packages and images', who(page, t.of(False), t.name), len(t.of(False)), 'A package or an image holds libraries too, and a library such as OpenSSL brings many algorithms. The project may use a few of them.' + (' ' + OPENSSL if in_openssl(t) else ''))
    elif in_openssl(t): out += paragraph(OPENSSL, 'note')
    return out


def in_openssl(t): return t.quantum or t.sort == 'post-quantum' or t.name.lower() in ('x25519', 'ed25519', 'eddsa', 'openssl')


def answer_of(site, t):
    """How many lists have it, as a sentence. How many sources have it is another question: a list can lack what its source names."""
    source, inside = len(t.of(True)), len(t.of(False))
    n, of = (source, many(site.sources, 'source')) if source else (inside, f'{site.inside} packages and images')
    return f'The {"list" if n == 1 else "lists"} of {n} of {of} {"names" if n == 1 else "name"} it.'


def facts_of(t):
    """Who has it, in one row for sources and one for packages and images. A name leads to its row in the table."""
    return [('In the source' if source else 'In packages and images', at, few((link(p.name, f'#in-{p.key}') for p in by_name(t.of(source))), 24, '#' + at)) for source, at in ((True, 'source'), (False, 'inside'))]


def some(found, most=4):
    names = list(dict.fromkeys(p.name for p in by_name(found)))
    return listed(names) if len(names) <= most + 1 else f'{", ".join(names[:most])} and {len(names) - most} more'


# A name that needs more words than its kind. Where the last three come from stands in FIPS 203, FIPS 204 and FIPS 205.
KNOWN = {'EC': 'a key on an elliptic curve, where the place does not say which algorithm uses it', 'ML-KEM': 'the post-quantum key encapsulation mechanism of FIPS 203, derived from CRYSTALS-Kyber', 'ML-DSA': 'the post-quantum signature algorithm of FIPS 204, derived from CRYSTALS-Dilithium',
         'SLH-DSA': 'the post-quantum signature algorithm of FIPS 205, based on SPHINCS+'}
PASSWORDS = re.compile(r'Argon2(i|d|id)?|bcrypt|scrypt|yescrypt|\w+crypt')


def kinds(t, sentence=0):
    """What an algorithm is, in the words for it in the lists: a few for a table, or one for a SENTENCE."""
    if t.kinds == {'kdf'} and PASSWORDS.fullmatch(t.name): return [('hashing passwords', 'a function for hashing passwords')[sentence]]
    if sentence and t.name in KNOWN: return [KNOWN[t.name]]
    if t.name == 'EC': return ['key on an elliptic curve']
    if re.fullmatch(r'RSA(-\d+)?|RSA-PKCS1-1\.5', t.name): return [('signature, public-key encryption', 'an algorithm for signatures and for public-key encryption')[sentence]]
    # A family such as ML-KEM has its hybrids too, but they are not what it is. And AES is a block cipher, whatever its modes do.
    if sentence and 'block-cipher' in t.kinds: return [KINDS['block-cipher'][1]]
    those = [KINDS[kind][sentence] for kind in KINDS if kind in t.kinds and not (kind == 'combiner' and 'kem' in t.kinds)]
    return [re.sub('^an? ', 'a post-quantum ', text) if sentence and t.quantum and 'post-quantum' not in text else text for text in dict.fromkeys(those)]


def algorithm(site, t):
    page, those = Page(site, t.address), kinds(t, 1)
    # The sizes of a family, the family of a size, and then what is used for the same thing.
    near = sorted((o for o in site.algorithms.values() if o is not t and (o.name in t.members or t.name in o.members)), key=lambda o: L.natural(o.name))
    rest = sorted((o for o in site.algorithms.values() if o is not t and o not in near and o.quantum == t.quantum and (o.kinds & t.kinds) - {'unknown'}), key=lambda o: (-o.projects, L.natural(o.name)))
    near += rest[:max(0, 8 - len(near))]
    words = [(f'{t.name} is {those[0]}. ' if len(those) == 1 else '') + (f'All its names count here, such as {listed(sorted(t.members, key=lambda n: (-site.algorithms[n].projects, L.natural(n)))[:2])}. ' if len(t.members) > 1 else '') + COUNTS,
             fill('{} A project that is missing here can still name and use it{}', WITHOUT, ': ' + GOES_TOO if t.name in IN_TLS else ', for example through a library.')]
    n = t.projects
    seen_in = ' and '.join(filter(None, ['in the source' if t.of(True) else '', 'in a package or an image' if t.of(False) else '']))
    return frame(page, f'Which projects use {t.name}? In the {"list" if n == 1 else "lists"} of {many(n, "open-source project")}', f'{some(t.found)}: {t.name} {seen_in}, in the {"list" if n == 1 else "lists"} of {many(n, "open-source project")}, each with {"version, file and line" if t.of(True) else "version and file"}.',
                 ask(fill('Which projects use {}?', breakable(t.name)), answer_of(site, t), [*facts_of(t), ('Related names', '', counted(page, near))], words) + holders(page, t))


def quantum(site):
    t = site.quantum
    page, source = Page(site, t.address), t.of(True)
    by = sorted((o for o in site.algorithms.values() if o.quantum), key=lambda o: (o.name not in FAMILIES, -len(o.of(True)), L.natural(o.name)))
    names = listed(o.name for o in by if o.name in FAMILIES) or 'ML-KEM, ML-DSA and SLH-DSA'
    words = [f'The names are {names}, alone or in a hybrid such as X25519MLKEM768. {COUNTS} A name in the code does not say that it is switched on.', MISSING]
    return frame(page, f'Which open-source projects use post-quantum cryptography? {names}', f'{some(source, 6)} name ML-KEM, ML-DSA or a hybrid such as X25519MLKEM768 in their source. Each place with version, file and line.',
                 ask(fill('Which projects use {} cryptography?', Html('<span class="k">post-quantum</span>')), answer_of(site, t), [*facts_of(t), ('Name by name', '', counted(page, by))], words) + holders(page, t))


def library(site, t):
    page, main, order = Page(site, t.address), Html(), by_name(t.found)
    plain = all(list(names) == [t.name] for names in t.found.values())
    for source, at, title in ((True, 'source', 'In the source'), (False, 'inside', 'In packages and images')):
        groups = []
        for p in order:
            if p.source != source: continue
            rows = [[*([] if plain else [page.topic(site.libraries[name])]), join(versions, ', ') or 'not said there', cell(places, page.to(p.address) + ('#libraries' if not p.new.image else ''))] for name, (versions, places) in t.found[p].items()]
            groups.append((f'in-{p.key}', [[(holder(page, p), len(rows)), *rows[0]], *rows[1:]]))
        if groups: main += section(at, title, table([('Project', 'n'), *([] if plain else [('Library', 'b')]), ('Its version', 'v' if not plain else 'b'), ('Where', 'p')], groups, 'who'), len(groups), OPENSSL if not source and in_openssl(t) else '')
    has = collections.defaultdict(set)
    for p, names in t.found.items() if plain else ():
        for version in names[t.name][0]: has[version].add(p.new.facts['repo'])
    counts = {version: len(those) for version, those in has.items()}
    top = sorted(sorted(counts, key=L.natural, reverse=True), key=lambda v: -counts[v])
    ranges = any(not version[:1].isalnum() for names in t.found.values() for versions, _ in names.values() for version in versions)
    near = sorted((o for o in site.libraries.values() if o is not t and (o.name in t.members or t.name in o.members or akin(o.name, t.name))), key=lambda o: (o.name not in t.members and t.name not in o.members, -o.projects, L.natural(o.name)))
    words = [(f'The packages that bring it to a language count here too, such as {listed(sorted(t.members, key=lambda n: (-site.libraries[n].projects, L.natural(n)))[:2])}. ' if t.name in t.members or t.name == 'OpenSSL' else f'All its packages count here, such as {listed(sorted(t.members, key=lambda n: (-site.libraries[n].projects, L.natural(n)))[:2])}. ' if t.members else '')
             + COUNTS + (' Where no file of a project settles the version, the range that it asks for stands there, such as >= 2.1.' if ranges else ''),
             'The lists take the libraries of a source from files such as go.mod, Cargo.lock and package-lock.json. A project that links with this one in another way is missing here.']
    n = t.projects
    return frame(page, f'Which projects use {t.name}? In the {"list" if n == 1 else "lists"} of {many(n, "open-source project")}, with {"its version" if n == 1 else "versions"}', f'{some(t.found)}: the library {t.name} in the {"list" if n == 1 else "lists"} of {many(n, "open-source project")}, each with its version and the file that names it.',
                 ask(fill('Which projects use {}?', breakable(t.name)), answer_of(site, t), [*facts_of(t), ('Versions', '', row_of((fill('{}{}', v, fill(' <i>({} projects)</i>', counts[v]) if counts[v] > 1 else '') for v in top[:10]), f' and {len(top) - 10} more' if len(top) > 10 else '')),
                                                                                             ('Related libraries', '', counted(page, near[:8]))], words) + main)


def overview(site, sort):
    """The page with all algorithms, or with all libraries."""
    page, topics, algorithms = Page(site, sort + '/'), list(getattr(site, sort).values()), sort == 'algorithms'
    def row(t):
        source = by_name(t.of(True))
        kind = [', '.join(kinds(t))] if algorithms else []
        return '', [[page.topic(t), *kind, str(len(source) or ''), str(len(t.of(False)) or ''), few(map(page.project, source), 8, page.to(t.address)) if source else '']]
    head = [('Algorithm' if algorithms else 'Library', 'n'), *([('What it is', 'w')] if algorithms else []), ('Sources', 'c'), ('Packages, images', 'c'), ('In the source of', 'q')]
    def part(at, title, those, word=''): return section(at, title, table(head, map(row, sorted(those, key=lambda t: L.natural(t.name))), 'names'), len(those), word) if those else Html()
    most = sorted(topics, key=lambda t: (-len(t.of(True)), L.natural(t.name)))
    # The rows are the names in the lists of sources, those that only packages and images have, and those that gather a family and are no name of their own.
    named, more, rest = sum(True in t.named for t in topics), sum(t.named == {False} for t in topics), sorted((t.name for t in topics if not t.named), key=L.natural)
    total = f'The lists of packages and images name {more} more.' + (f' {many(len(rest), "row")} {"gathers" if len(rest) == 1 else "gather"} the {"sizes" if algorithms else "packages"} of a family: {listed(rest)}.' if rest else '') + f' Together these are the {many(len(topics), "row")} below. {COUNTS}'
    def top(those, n): return counted(page, [t for t in those if t.of(True)][:n], lambda t: len(t.of(True)))
    if algorithms:
        after, before = [t for t in most if t.quantum], [t for t in most if not t.quantum]
        return frame(page, 'Which algorithms do open-source projects use? From AES to ML-KEM', f'{many(named + more, "algorithm")} in the lists of {many(site.repositories, "open-source project")}, among them {listed(t.name for t in before[:5])}. Each name leads to the projects that have it, with file and line.',
                     ask(fill('Which algorithms do {} projects use?', Html('<span class="k">open-source</span>')), f'The lists of {many(site.sources, "source")} name {many(named, "algorithm")}.', [('In most sources', '', top(before, 12)), ('Post-quantum', 'post-quantum', top(after, 12))],
                         [total, 'A name such as AES, RSA or ML-KEM counts all its sizes. Each name leads to the projects that have it, with file and line.'])
                     + part('post-quantum', 'Post-quantum algorithms', after, MISSING) + part('other', 'Other algorithms', before))
    return frame(page, 'Which cryptographic libraries do open-source projects use?', f'{many(named + more, "library")} of cryptography in the lists of {many(site.repositories, "open-source project")}, among them {listed(t.name for t in most[:4])}. Each name leads to the projects that have it, with version and file.',
                 ask(fill('Which cryptographic libraries do {} projects use?', Html('<span class="k">open-source</span>')), f'The lists of {many(site.sources, "source")} name {many(named, "library")}.', [('In most sources', '', top(most, 14))],
                     [total, 'The lists take the libraries of a source from files such as go.mod, Cargo.lock and package-lock.json. A library that a project links with in another way is missing here.']) + part('all', 'All libraries', topics))


def missing(site):
    page = Page(site, '404.html')
    return frame(page, 'There is no page at this address: CBOM examples', 'There is no page at this address.', ask('There is no page at this address.', 'Look it up by its name.', [], [
        fill('Use the search field above, or see {}, {} and {}.', link('all projects', page.to('')), link('all algorithms', page.to('algorithms/')), link('all libraries', page.to('libraries/')))]))


# ---------------------------------------------------------------- the files beside the pages

# What people type for a name that stands in the lists in another way.
ALSO = {'ML-KEM': 'Kyber', 'ML-DSA': 'Dilithium', 'SLH-DSA': 'SPHINCS', '3DES': 'Triple DES TDEA', 'x25519': 'Curve25519', 'ECDSA-P-256': 'secp256r1 prime256v1 ES256', 'ECDSA-P-384': 'secp384r1 ES384', 'ECDSA-P-521': 'secp521r1 ES512',
        'FFDHE': 'Diffie-Hellman DHE', 'FFDH': 'Diffie-Hellman DH', 'EdDSA': 'Ed25519 Ed448', 'RC4': 'Arcfour', 'pyca/cryptography (PyPI)': 'Python cryptography', 'golang.org/x/crypto': 'Go x/crypto'}


def search_index(site):
    """What the search field looks through. A project: name, word in its address, what it is. An algorithm or a library: name, word in its address, number of projects, what it is, other words for it."""
    def word(t): return t.address.split('/')[-2]
    def topic(t):
        # AES-256-GCM is on the page of AES-256, and "GCM" has to lead there.
        names = {name for found in t.found.values() for name in found} if t.sort == 'algorithms' and not t.members else set()
        more = sorted({part for name in names for part in re.split('[^A-Za-z0-9]+', name)} - set(re.split('[^A-Za-z0-9]+', t.name)) - {''})
        return [seen(t.name), word(t), t.projects, ', '.join(kinds(t)) if t.sort == 'algorithms' else 'library', ' '.join(filter(None, [ALSO.get(t.name, ''), *more]))]
    def topics(those): return [topic(t) for t in sorted(those.values(), key=lambda t: L.natural(t.name))]
    return json.dumps({'projects': [[seen(p.name), word(p), seen(', '.join(filter(None, [p.about, '' if p.source else p.what])))] for p in site.projects], 'algorithms': topics(site.algorithms), 'libraries': topics(site.libraries)},
                      ensure_ascii=True, separators=(',', ':')).encode('ascii') + b'\n'


def everything(site):
    """Every file of the site: path -> content. A list is a path of its own, because it is copied as it is."""
    pages = {'': (start(site), site.made), 'algorithms/': (overview(site, 'algorithms'), site.made), 'libraries/': (overview(site, 'libraries'), site.made), 'post-quantum/': (quantum(site), site.made)}
    for p in site.projects: pages[p.address] = project(site, p), p.new.facts['made']
    for topics, write in ((site.algorithms, algorithm), (site.libraries, library)):
        for t in topics.values(): pages[t.address] = write(site, t), max(p.new.facts['made'] for p in t.found)
    out = {at + 'index.html': text.encode('utf-8') for at, (text, _) in pages.items()}
    out['404.html'] = missing(site).encode('utf-8')
    thin = {p.address for p in site.projects if p.thin}
    rows = ''.join(f'<url><loc>{html.escape(HOME + at)}</loc><lastmod>{day_}</lastmod></url>\n' for at, (_, day_) in sorted(pages.items()) if at not in thin)
    out['sitemap.xml'] = f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{rows}</urlset>\n'.encode('ascii')
    out['robots.txt'] = f'User-agent: *\nAllow: /\n\nSitemap: {HOME}sitemap.xml\n'.encode('ascii')
    out |= site.static
    for p in site.projects:
        for v in p.versions:
            for key, _, _, file in v.files: out[f'{v.at}/{key}.cbom.json'] = file
    return out


# A file of the site has such a path and no other one.
PATH = re.compile(r'(?:(?:projects|algorithms|libraries)/(?:[a-z0-9][a-z0-9-]{0,99}/)?|post-quantum/)?index\.html|404\.html|sitemap\.xml|robots\.txt|style\.css|search\.js(?:on)?|icon\.svg|lists/[a-z0-9-]+/[A-Za-z0-9][A-Za-z0-9._+-]{0,99}/[a-z0-9-]+\.cbom\.json')


def write(files, folder):
    """Writes the site into FOLDER. What an older run has left there goes away, and a folder with something else in it is not touched."""
    if any(not PATH.fullmatch(at) or '..' in at for at in files): raise L.Stop('a file of the site would get a path that is not allowed')
    if folder.is_symlink() or folder.exists() and not folder.is_dir(): raise L.Stop('the folder for the site is something else')
    if folder.is_dir():
        if any(folder.iterdir()) and not all((folder / name).is_file() for name in ('sitemap.xml', 'search.json', 'index.html')): raise L.Stop('the folder for the site holds something else')
        shutil.rmtree(folder)
    for at, content in files.items():
        to = folder / at
        to.parent.mkdir(parents=True, exist_ok=True)
        to.write_bytes(content if isinstance(content, bytes) else content.read_bytes())


def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument('folder', nargs='?', type=pathlib.Path, default=HERE.parent / 'site')
    folder = a.parse_args().folder
    files = everything(Site(L.load()))
    write(files, folder)
    pages = [content for at, content in files.items() if at.endswith('.html')]
    print(f'{len(pages)} pages with {size(sum(map(len, pages)))}, and {sum(at.startswith("lists/") for at in files)} lists with {size(sum(f.stat().st_size for at, f in files.items() if at.startswith("lists/")))}')


if __name__ == '__main__':
    try: main()
    except L.Stop as e: sys.exit(f'stopped: {e}')
