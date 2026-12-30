#!/usr/bin/env python3
"""Tests of site.py: with hostile texts in every place where a text of another project gets into a page, an address, the index
of the search field or the facts for search engines, and then with the whole library. Nothing is fetched and nothing in the
library is changed.

  python3 -I tools/test_site.py"""
import collections, html, html.parser, importlib.util, json, pathlib, re, subprocess, sys, tempfile, unittest, urllib.parse, xml.etree.ElementTree

HERE = pathlib.Path(__file__).resolve().parent


def loaded(name, file):
    spec = importlib.util.spec_from_file_location(name, HERE / file)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


S, T = loaded('website', 'site.py'), loaded('test_library', 'test_library.py')
L = S.L
REPOSITORY = HERE.parent

# Texts that try to become a part of a page, of its facts, of an address or of the path of a file.
HOSTILE = [*T.HOSTILE, '</script><script>alert(1)</script>', '</title><script>alert(1)</script>', '</code></pre><script src=//evil.invalid/x.js></script>', '"><img src=x onerror=alert(1)>', "' onmouseover='alert(1)", '" autofocus onfocus="alert(1)',
           'javascript:alert(1)', 'data:text/html,<script>alert(1)</script>', '<!--', '--><b>', ']]><b>', '<![CDATA[x]]>', '<?xml x?>', '{0}{}{x}', '{{0}}', '%s%n', '&quot;&gt;&lt;b&gt;', '&amp;lt;b&amp;gt;', '&#60;b&#62;', '\\u003c/script\\u003e', '\u2028\u2029\x85', '\x01\x1b[31m\x7f',
           'a\r\n\tb', '..', '.', '/', '../../index.html', '%2e%2e%2f', 'index.html', '//evil.invalid/x', '\\\\evil.invalid\\x', '?q=1#x', '__proto__', 'constructor', 'a' * 5000, '\u00e9' * 300, '\ud800', '\u202e\u2066x', 'a\u200bb', '\u0430es', '\U0001f511',
           '<a href="https://evil.invalid">x</a>', '`</code><b>`', '[x](javascript:alert(1))', '[x](https://github.com/x"onclick="alert(1))', '| x |', '\n\n## What changed since 1.0\n\n<b>x</b>', '\n```\n<b>x</b>\n```\n', '<br>', '\\', '\\|', "\\'", '-', ' ', 'NUL']

# Every element that a page of ours has, with its attributes. The style and the address of a picture are not among them.
MAY = {'html': 'lang', 'head': '', 'meta': 'charset http-equiv content name property', 'title': '', 'link': 'rel href type', 'script': 'src defer type', 'body': '', 'header': '', 'nav': 'aria-label', 'main': 'id', 'footer': '', 'a': 'class href download aria-current',
       'div': 'class hidden', 'section': 'id', 'h1': '', 'h2': '', 'p': 'class role', 'dl': '', 'dt': '', 'dd': '', 'ul': '', 'li': '', 'table': 'class', 'thead': '', 'tbody': 'id', 'tr': '', 'th': 'class scope rowspan data-is', 'td': 'class rowspan data-is', 'span': 'class',
       'b': '', 'i': '', 'small': '', 'code': '', 'pre': 'tabindex', 'time': 'datetime', 'details': '', 'summary': '', 'noscript': '', 'form': 'class role data-index', 'label': 'for', 'br': '', 'wbr': '',
       'input': 'id type placeholder autocomplete autocapitalize spellcheck maxlength'}
EMPTY = {'meta', 'link', 'input', 'br', 'wbr'}
OUTSIDE = ('https://github.com/', 'https://quantumsequrity.com/', 'https://www.apache.org/licenses/')


class Read(html.parser.HTMLParser):
    """A page, read strictly: what no page of ours has is a fault."""
    def __init__(self, text):
        super().__init__()
        self.text, self.open, self.tags, self.faults, self.ids, self.words, self.facts, self.of = text, [], [], [], [], [], [], collections.defaultdict(str)
        self.feed(text); self.close()
        if self.open: self.faults.append(f'left open: {self.open}')

    def handle_starttag(self, tag, attrs):
        names = [name for name, _ in attrs]
        if tag not in MAY or set(names) - set(MAY.get(tag, '').split()) or len(names) != len(set(names)): self.faults.append(f'<{tag} {names}>')
        self.tags.append((tag, dict(attrs)))
        if 'id' in names: self.ids.append(dict(attrs)['id'])
        if tag not in EMPTY: self.open.append(tag)

    def handle_endtag(self, tag):
        if not self.open or self.open.pop() != tag: self.faults.append(f'</{tag}>')

    def handle_data(self, data):
        inside = self.open[-1] if self.open else ''
        self.of[inside] += data
        if inside == 'script': self.facts.append(data)
        else: self.words.append(data)

    def handle_decl(self, decl):
        if decl != 'doctype html': self.faults.append(decl)

    def handle_comment(self, data): self.faults.append(f'comment {data}')

    def handle_pi(self, data): self.faults.append(f'instruction {data}')

    def unknown_decl(self, data): self.faults.append(f'declaration {data}')

    def all(self, tag, attr): return [attrs[attr] for t, attrs in self.tags if t == tag and attr in attrs]

    def meta(self, name): return [attrs['content'] for t, attrs in self.tags if t == 'meta' and name in (attrs.get('name'), attrs.get('property'), attrs.get('http-equiv'))]

    def plain(self): return re.sub(r'\s+', ' ', ''.join(self.words)).strip()


def called(entry, **more):
    """The entry, with something more to say about its place."""
    entry['evidence']['occurrences'][0].update(more)
    return entry


def algorithm(name, where='a.go', primitive='hash', quantum='vulnerable'): return T.Index.algorithm(None, name, where, primitive, None, quantum)


def library(name, version=None, where='go.mod'): return T.Index.library(None, name, version, where)


SOURCE = T.RIGHT
PACKAGE = {**T.RIGHT, 'key': 'package', 'name': 'Package', 'package': 'a.rpm', 'what': 'the release package'}
IMAGE = {**T.RIGHT, 'key': 'image', 'name': 'Image', 'images': [{'key': 'image', 'name': 'Image', 'image': 'example.com/right/right:{version}'}]}


def facts_of(p, version='1.0'):
    facts = T.facts_of(p, version)
    if p is SOURCE or 'package' not in p and 'images' not in p: return facts
    facts = {k: v for k, v in facts.items() if k not in ('commit', 'date')}
    if 'package' in p: return {**facts, 'date': '2026-12-29', 'package': 'a.rpm', 'sha256': 'a' * 64}
    return {**facts, 'images': [{'key': i['key'], 'name': i['name'], 'version': version, 'image': 'example.com/right/right:' + version, 'sha256': 'a' * 64, 'date': '2026-12-29'} for i in p['images']]}


def made(*given, pages=True):
    """The site of a library that holds these lists: (project, entries) or (project, entries, version)."""
    with tempfile.TemporaryDirectory() as t:
        root = pathlib.Path(t)
        for p, entries, *version in given:
            version = version[0] if version else '1.0'
            doc, facts = T.document(p, version, *entries), facts_of(p, version)
            L.leave_out_addresses(doc)
            folder = T.store(root, p, version, doc, facts)
            if pages: (folder / 'README.md').write_text(L.page(p, facts, {p['key']: doc}), encoding='utf-8')
        site = S.Site({'tool': T.TOOL, 'projects': list({p['key']: p for p, *_ in given}.values())}, root)
        return site, {at: content if isinstance(content, bytes) else content.read_bytes() for at, content in S.everything(site).items()}


def full(x):
    """Lists with the text X in every role that a text of another project can have."""
    asset = {'type': 'cryptographic-asset', 'evidence': {'occurrences': [{'location': x, 'line': 3}]}}
    protocol = {**asset, 'bom-ref': 'protocol', 'name': x, 'cryptoProperties': {'assetType': 'protocol', 'protocolProperties': {'type': 'tls', 'version': x}}}
    key = {**asset, 'bom-ref': 'key', 'name': x + ' public key', 'cryptoProperties': {'assetType': 'related-crypto-material', 'relatedCryptoMaterialProperties': {'type': 'public-key'}}}
    certificate = {**asset, 'bom-ref': 'certificate', 'name': 'CN=' + x, 'cryptoProperties': {'assetType': 'certificate', 'certificateProperties': {
        'subjectName': 'CN=' + x, 'issuerName': 'CN=' + x, 'notValidAfter': x, 'relatedCryptographicAssets': [{'type': 'publicKey', 'ref': 'key'}, {'type': 'algorithm', 'ref': x + x}]}}}
    calls = called(T.entry('calls', 'Unknown (chosen at run time)', x, line=7), symbol=x, additionalContext='call in source code; whether it ever runs is not known')
    names = [algorithm(x, x), algorithm(x, 'b.go', 'kem', 'post-quantum'), called(algorithm(x + ' 2', x), symbol='AES_' + x), library(x, x, x), library(x + ' (npm)', x, 'package-lock.json'), called(library(x + ' (asked)', '>= ' + x, 'package.json'), additionalContext='asked for: ' + x)]
    inside = [algorithm(x, 'opt/' + x), algorithm('SHA-256', x + '!/' + x, 'hash'), called(algorithm('AES-256-GCM', 'usr/lib/' + x, 'ae'), symbol='EVP_' + x, additionalContext=x), library(x, x, 'usr/lib/' + x), called(library('OpenSSL', '3.5.0', 'usr/lib/libcrypto.so.3'), additionalContext=x)]
    return (SOURCE, [*names, calls, protocol, key]), (PACKAGE, [*inside, certificate, key, protocol]), (IMAGE, [*inside, certificate, key])


def field(page, name):
    """What the facts at the top of a page tell beside NAME."""
    m = re.search(rf'<dt>(?:<a [^>]*>)?{re.escape(name)}(?:</a>)?</dt><dd>(.*?)</dd></div>', page.text, re.S)
    return re.sub(r'\s+', ' ', html.unescape(re.sub('<[^>]*>', '', m[1]))).strip() if m else ''


def names_in(components, kind='algorithm'):
    """The names of one kind in a file, wherever they stand there."""
    return {what[1] for c in components if (what := L.label(c)) and what[0] == kind}


def offers(words):
    """What brings the hybrid for TLS by itself, from the words in about.json: not a Go before 1.24."""
    return [name for name, _, version in (x.partition(' ') for x in words) if not version or int(version.split('.')[1]) >= 24]


# The name of a post-quantum algorithm, however a project writes it.
AFTER = re.compile(r'(?i)ml-?kem|ml-?dsa|slh-?dsa|kyber|dilithium|sphincs|falcon|fn-?dsa|\bs?ntru|mceliece|frodo|\bhqc\b|\bbike\b|xmss|\blms\b')
ONLY = 'outside of places such as tests, examples and documentation'


def aside(x):
    """A list that has the text X only in tests and beside its groups for TLS, so that it gets into the sentences on them."""
    return SOURCE, [algorithm('SHA-256'), algorithm(x, 'tests/' + x, 'kem', 'post-quantum'), library(x, x, 'tests/' + x), algorithm('ECDHE-P-256', x), algorithm('x25519', x), library('ml-kem ' + x, x, 'Cargo.lock')]


class Page(unittest.TestCase):
    """What is true for every page, whatever stands in the lists."""
    def look(self, files, note=''):
        """Reads each page strictly, follows each link, and gives the pages."""
        pages = {at: Read(text.decode('utf-8')) for at, text in files.items() if at.endswith('.html')}
        for at, page in pages.items():
            self.assertEqual(page.faults, [], (note, at))
            # No sign that is invisible, that turns the direction or that belongs to a terminal.
            self.assertNotRegex(page.text, '[\x00-\x09\x0b-\x1f\x7f-\x9f\u200b-\u200f\u2028-\u202f\u2060-\u206f\ufeff]', (note, at))
            head = page.text[:page.text.index('<title>')]
            self.assertEqual((page.meta('Content-Security-Policy'), head.count('<meta'), '<script' in head, '<link' in head), ([S.POLICY], 3, False, False), at)
            self.assertEqual((page.text.count('<title>'), page.text.count('<h1>'), len(page.ids)), (1, 1, len(set(page.ids))), (note, at))
            self.assertEqual([attrs for tag, attrs in page.tags if tag == 'script' and 'src' not in attrs and attrs != {'type': 'application/ld+json'}], [], at)
            self.assertIn('The projects did not make or check these files.', page.plain(), at)
            self.assertEqual(sum(to.startswith(S.CHANGE) for to in page.all('a', 'href')), 1, at)
            here = S.HOME + ('' if at == 'index.html' else at.removesuffix('index.html'))
            self.assertEqual(page.all('link', 'href')[0] if page.tags and 'canonical' in page.all('link', 'rel') else None, None if at == '404.html' else here)
            for to in [*page.all('a', 'href'), *page.all('link', 'href')[-2:], *page.all('script', 'src'), *page.all('form', 'data-index')]:
                self.assertRegex(to, r'^[!-~]+$', (note, at)); self.assertNotRegex(to, r'["\'<>`\\{}|^]', (note, at))
                whole = urllib.parse.urljoin(here, to)
                if not whole.startswith(S.HOME): self.assertTrue(to.startswith(OUTSIDE), (note, at, to)); continue
                path, _, part = whole.removeprefix(S.HOME).partition('#')
                path = urllib.parse.unquote(path.partition('?')[0])
                path += 'index.html' if not path or path.endswith('/') else ''
                self.assertIn(path, files, (note, at, to))
                if part: self.assertIn(part, pages[path].ids, (note, at, to))
        return pages


class Hostile(Page):
    def test_a_hostile_text_stays_a_text_in_every_place(self):
        for x in HOSTILE:
            _, files = made(*full(x))
            pages = self.look(files, x)
            # It stands there as a reader can see it, and not only in the index of the search field.
            for at in ('projects/right/index.html', 'projects/package/index.html', 'projects/image/index.html'):
                if x.strip() and len(x) < 100: self.assertIn(re.sub(r'\s+', ' ', S.seen(x)).strip(), pages[at].plain(), (x, at))
            for at, page in pages.items():
                for facts in page.facts:
                    if not facts: continue
                    self.assertNotRegex(facts, '[<>&]', (x, at)); self.assertTrue(facts.isascii(), (x, at))
                    for one in (json.loads(facts) if facts.startswith('[') else [json.loads(facts)]): self.assertIn(one['@type'], ('Dataset', 'DataCatalog'))
            for at in files: self.assertRegex(at, S.PATH.pattern + r'\Z', x)
            # The files have the same names after an unpacker or another system has touched them.
            self.assertEqual(len({at.lower() for at in files}), len(files), x)

    def test_a_hostile_text_stays_a_text_in_the_sentences_on_the_rest_of_a_file(self):
        for x in HOSTILE:
            page = self.look(made(aside(x))[1], x)['projects/right/index.html']
            if len(re.sub(r'[\W_]', '', x)) > 3 and len(x) < 100: self.assertIn(' only in tests: ' + re.sub(r'\s+', ' ', S.seen(x)).strip(), page.plain(), x)
            self.assertIn('For TLS it shows groups in ', page.plain(), x)

    def test_a_hostile_name_of_ours_is_a_text_too(self):
        for x in HOSTILE:
            p = {**SOURCE, 'name': x, 'about': x}
            with tempfile.TemporaryDirectory() as t:
                doc, facts = T.document(p, '1.0', algorithm('SHA-256')), facts_of(p)
                folder = T.store(pathlib.Path(t), p, '1.0', doc, facts)
                (folder / 'README.md').write_text('# x\n', encoding='utf-8')
                files = S.everything(S.Site({'tool': T.TOOL, 'projects': [p]}, pathlib.Path(t)))
                self.look({at: c if isinstance(c, bytes) else c.read_bytes() for at, c in files.items()}, x)

    def test_the_index_of_the_search_field(self):
        for x in HOSTILE:
            index = made(*full(x))[1]['search.json']
            self.assertRegex(index, rb'\A[ -~]*\n\Z')
            index = json.loads(index)
            self.assertEqual(sorted(index), ['algorithms', 'libraries', 'projects'])
            for part, rows in index.items():
                for name, word, *rest in rows:
                    self.assertRegex(word, r'\A[a-z0-9]+(-[a-z0-9]+)*\Z', x); self.assertEqual([type(one) for one in rest], [str] if part == 'projects' else [int, str, str])
                    self.assertNotRegex(name, '[\x00-\x1f\u2028\u2029\u202e]', x)

    def test_the_script_makes_no_page_out_of_a_text(self):
        script = (S.WEB / 'search.js').read_text(encoding='utf-8')
        self.assertNotRegex(script, r'(?i)innerHTML|outerHTML|insertAdjacent|document\.write|\beval\b|Function\s*\(|setAttribute|srcdoc|DOMParser|createContextualFragment|https?:|cookie|Storage|sendBeacon|XMLHttp|import\s*\(')
        self.assertEqual(re.findall(r'fetch\(([^)]*)\)', script), ['index'])

    def test_an_address_has_only_small_letters_digits_and_hyphens(self):
        names = {name: 1 for name in HOSTILE} | {'AES-128': 9, 'aes_128': 3, 'AES 128': 5, 'SHA-512/256': 2, 'SHA-512-256': 1, 'x' * 60: 1, 'x' * 61: 1, 'x' * 61 + 'y': 1}
        words = S.addresses(names)
        for name, word in words.items(): self.assertRegex(word, r'\A[a-z0-9]+(-[a-z0-9]+)*\Z', name); self.assertLess(len(word), 80, name)
        self.assertEqual(len(set(words.values())), len(names))
        # The one that more projects have keeps the plain word, in whatever order they come.
        self.assertEqual((words['AES-128'], words['SHA-512/256']), ('aes-128', 'sha-512-256'))
        self.assertEqual(S.addresses(dict(reversed(names.items()))), words)

    def test_a_place_leads_only_into_its_project(self):
        for x in HOSTILE + ['../x.go', '/etc/x', 'a/../../x', './x']:
            to = S.place(facts_of(SOURCE), {'location': x, 'line': 4}).to
            if to: self.assertRegex(to, r"\Ahttps://github\.com/some/right/blob/a{40}/[A-Za-z0-9%/._~-]+#L4\Z", x); self.assertNotRegex(to, r'/\.\.?(/|#)', x)
            self.assertEqual(S.place(facts_of(PACKAGE), {'location': x, 'line': 4}).to, '', x)


class Content(Page):
    def words(self, files, at): return Read(files[at].decode('utf-8')).plain()

    def test_a_private_thing_or_a_missing_page_stops_the_site(self):
        with self.assertRaises(L.Stop): made((SOURCE, [called(algorithm('RSA'), symbol=T.PRIVATE)]))
        with self.assertRaises(L.Stop): made((SOURCE, [algorithm('RSA')]), pages=False)
        with self.assertRaises(L.Stop): S.Site({'tool': T.TOOL, 'projects': []})

    def test_a_name_that_says_nothing_has_no_page(self):
        site, files = made((SOURCE, [algorithm('SHA-256'), called(T.entry('u', 'Unknown (chosen at run time)', 'b.go'), symbol='newHash'), T.entry('v', 'Unknown hash function', 'c.go')]), (IMAGE, [library('libfoo.so.3', None, 'usr/lib/libfoo.so.3'), algorithm('SHA-256', 'usr/lib/libfoo.so.3')]))
        self.assertEqual((sorted(site.algorithms), sorted(site.libraries)), (['SHA-256'], []))
        self.assertNotRegex(files['search.json'].decode() + files['sitemap.xml'].decode(), '(?i)unknown|libfoo')
        self.assertIn('The list has 1 place whose algorithm it does not name.', self.words(files, 'projects/right/index.html'))

    def test_a_size_is_on_the_page_of_its_family_too(self):
        for name, of in {'ML-KEM-768': 'ML-KEM', 'X25519MLKEM768': 'ML-KEM', 'SecP384r1MLKEM1024': 'ML-KEM', 'ML-DSA-65': 'ML-DSA', 'SLH-DSA-SHA2-128s': 'SLH-DSA', 'AES-256': 'AES', 'RSA-PSS': 'RSA', 'DSA-1024': 'DSA', 'ECDSA-P-256': 'ECDSA', 'Ed25519': 'EdDSA', 'Argon2id': 'Argon2', 'SHA3-256': 'SHA3'}.items(): self.assertEqual(S.family(name), [of])
        for name in ('ML-KEM', 'AES', 'SHA-256', 'x25519', 'ECDH', 'RSA', 'HMAC'): self.assertEqual(S.family(name), [], name)
        self.assertEqual(S.family('openssl-sys (crates.io)', S.BRANDS), ['OpenSSL'])

    def test_one_project_with_two_lists_counts_once(self):
        site, files = made((SOURCE, [algorithm('SHA-256')]), ({**PACKAGE, 'name': 'Right'}, [algorithm('SHA-256', 'a.rpm!/x')]))
        self.assertEqual((site.algorithms['SHA-256'].projects, site.repositories, len(site.projects)), (1, 1, 2))
        self.assertIn('Which projects use SHA-256? In the list of 1 open-source project', files['algorithms/sha-256/index.html'].decode())
        # One number everywhere: the table counts projects, and the sentence above it tells of the second row.
        said = self.words(files, 'index.html')
        self.assertIn('inside 1 open-source project:', said); self.assertIn('All projects 1 ', said); self.assertIn('Right has two rows', said)

    def test_what_is_missing_in_a_list_is_not_told_as_missing_in_the_project(self):
        _, files = made((SOURCE, [algorithm('SHA-256')]))
        said = self.words(files, 'projects/right/index.html')
        for words in ('The list names none. The source can still name one, and ', 'Right can still link with one.', 'something that is missing here can still be in Right.'): self.assertIn(words, said)
        self.assertIn('A project that is missing here can still name and use it', self.words(files, 'algorithms/sha-256/index.html'))
        self.assertIn(f'An empty field at the end says that the list names none {S.OUTSIDE}. The source can still name one, and Go ', self.words(files, 'index.html'))

    def test_a_project_can_still_use_what_fits_its_language(self):
        p = made((SOURCE, [algorithm('SHA-256')]))[0].projects[0]
        self.assertEqual(p.tls, ['Go', 'OpenSSL'], 'both, when nothing is known about the project')
        for names, words in {('Go',): ', and Go (from 1.24 on) offers X25519MLKEM768 for TLS when no list of groups is set.', ('OpenSSL',): ', and OpenSSL (from 3.5 on) offers X25519MLKEM768 for TLS when no list of groups is set.',
                             ('Java',): ', and Java (27, and 25 from 25.0.5 on) offers X25519MLKEM768 for TLS when no list of groups is set.', ('Go', 'OpenSSL'): ', and Go (from 1.24 on) and OpenSSL (from 3.5 on) offer X25519MLKEM768 for TLS when no list of groups is set.', (): '.'}.items():
            p.tls = list(names)
            self.assertEqual(html.unescape(S.none_named(p)).replace('\xa0', ' '), 'The list names none. The source can still name one' + words)
        # A program keeps what the Go in its go.mod does, and the hybrid came with 1.24.
        for words, tls in ((['Go 1.23'], []), (['Go 1.9', 'OpenSSL'], ['OpenSSL']), (['Go 1.24'], ['Go']), (['Go 1.27', 'OpenSSL'], ['Go', 'OpenSSL']), (['Go', 'Java'], ['Go', 'Java']), ([], [])): self.assertEqual(S.Project(SOURCE, {'right': ['x', *words]}, p.versions).tls, tls, words)

    def test_a_library_with_a_post_quantum_name_is_not_told_as_missing(self):
        for held, said in ((['ml-kem'], 'The list names no such algorithm, but a library: ml-kem 0.2.3. The source can still name one. '), (['ml-kem', 'liboqs-kyber'], 'The list names no such algorithm, but libraries: liboqs-kyber 0.2.3, ml-kem 0.2.3. The source can still name one. '), (['kyverno'], 'The list names none. The source can still name one, and Go ')):
            page = self.words(made((SOURCE, [algorithm('SHA-256'), *(library(name, '0.2.3', 'Cargo.lock') for name in held)]))[1], 'projects/right/index.html')
            self.assertIn(said, page); self.assertEqual('The list names none.' in page, held == ['kyverno'])

    def test_groups_for_tls_stand_with_the_file_that_sets_them(self):
        def said(*entries): return self.words(made((SOURCE, [algorithm('SHA-256'), *entries]))[1], 'projects/right/index.html')
        page = said(algorithm('ECDHE-P-256', 'net/tls.go'), algorithm('x25519', 'net/tls.go'), algorithm('x448', 'vpn.go'))
        self.assertIn('The list names none. For TLS it shows groups in net/tls.go: ECDHE-P-256, x25519. Elsewhere the source can still name one, and Go ', page)
        self.assertIn(' in a.go and 1 more file: ECDHE-P-256, ECDHE-P-384. Elsewhere ', said(algorithm('ECDHE-P-256', 'b.go'), algorithm('ECDHE-P-384', 'a.go')))
        # Without its curve ECDHE is no group, x25519 alone can be for something else, and a test sets nothing for the program.
        for other in (algorithm('ECDHE', 'tls.go'), algorithm('x25519', 'vpn.go'), algorithm('ECDHE-P-256', 'tests/tls.go')):
            self.assertNotIn('shows groups', said(other)); self.assertIn('The list names none. The source can still name one, and Go ', said(other))

    def test_what_stands_only_in_tests_is_told_with_its_place(self):
        page = self.words(made((SOURCE, [algorithm('SHA-256'), algorithm('ML-KEM-768', 'x/tests/a.go', 'kem', 'post-quantum'), algorithm('ML-DSA-65', 'docs/a.md', 'signature', 'post-quantum'), library('foo', '1.0', 'x/tests/go.mod')]))[1], 'projects/right/index.html')
        self.assertIn('The list names some only in tests and documentation: ML-DSA-65, ML-KEM-768. Elsewhere the source can still name one, and Go ', page)
        self.assertIn('The list names one only in tests: foo 1.0. It takes them from files such as ', page); self.assertNotIn('names none', page)
        page = self.words(made((SOURCE, [algorithm('SHA-256'), algorithm('ML-KEM-768', 'tests/a.go', 'kem', 'post-quantum'), library('ml-kem', '0.2.3', 'Cargo.lock')]))[1], 'projects/right/index.html')
        self.assertIn('The list names one only in tests: ML-KEM-768. It also names a library: ml-kem 0.2.3. Elsewhere the source can still name one. ', page)

    def test_a_value_from_a_variable_is_no_name(self):
        names = ['Unknown ("$ssl_cipher") (the character $ could not be placed))', 'Unknown (${WSREP_CIPHER-} (the character $ could not be placed))', 'Unknown (self.args.ssl_ciphers)', 'Unknown (ssl_cipher)']
        page = self.words(made((SOURCE, [algorithm('SHA-256'), T.entry('x', 'Unknown (XSalsa20)', 'x.go'), *(called(T.entry(f'v{n}', name, f'v{n}.sh'), symbol='TLS settings') for n, name in enumerate(names))]))[1], 'projects/right/index.html')
        self.assertRegex(page, r'a value from a variable ?4 ?v0\.sh:\d+ ?v1\.sh'); self.assertIn('The list has 4 places whose algorithm it does not name.', page); self.assertIn(', and a value from a variable under "Unknown" with its code.', page); self.assertIn('The file also has Unknown (XSalsa20), which the tables below do not show.', page)
        for part in ('$', 'could not be placed', 'ssl_cipher'): self.assertNotIn(part, page)
        for name in ('Unknown (chosen at run time)', 'Unknown (PBE)', 'Unknown (KECCAK-256)', 'Unknown (Salsa20/12)', 'Unknown (CBC, block cipher not known)', 'Unknown (TLS_FALLBACK_SCSV (a signalling value))'): self.assertIsNone(S.FROM_A_VARIABLE.fullmatch(name), name)

    def test_every_version_of_a_library_is_named(self):
        for versions, said in ((['0.9.1'], 'foo 0.9.1'), (['3.6.5', '3.0.22', '4.0.3', '3.5.10'], 'foo 3.0.22, 3.5.10, 3.6.5 and 4.0.3'), ([f'1.{n}' for n in range(9)], 'foo 1.0, 1.1, 1.2, 1.3, 1.4, 1.5 and 3 more')):
            _, files = made((IMAGE, [algorithm('SHA-256', 'a'), *(library('foo', version, f'usr/lib/{n}/foo') for n, version in enumerate(versions))]))
            self.assertIn(f'Libraries{said} ', self.words(files, 'projects/image/index.html'))

    def test_a_page_says_what_its_tables_leave_out(self):
        key = {**T.entry('key', 'RSA-2048 public key', 'keys/a.pem'), 'cryptoProperties': {'assetType': 'related-crypto-material', 'relatedCryptoMaterialProperties': {'type': 'public-key'}}}
        for entries, said in (([algorithm('SHA-256')], 'The tables below name everything in the file.'), ([algorithm('SHA-256'), algorithm('MD5', 'scripts/a.sh'), algorithm('MD5', 'x/tests/a.go')], 'The tables below leave out tests and the folder scripts. The file has all of that, except for private keys, signatures and what else we leave out. '),
                              ([algorithm('SHA-256'), algorithm('MD5', 'docs/a.md'), key], 'The tables below leave out documentation. The file has all of that, except for private keys, signatures and what else we leave out. It also has 1 public key, which the tables do not show. ')):
            page = Read(made((SOURCE, entries))[1]['projects/right/index.html'].decode())
            self.assertIn(said, page.plain()); self.assertNotIn('`', page.text)
        self.assertEqual(S.inline('`a/b/c.go`, `Unknown (Salsa20/12)` and `x`'), '<code><i>a/b/</i><wbr>c.go</code>, <code>Unknown (Salsa20/12)</code> and <code>x</code>')

    def test_a_long_name_can_break_wherever_it_stands(self):
        rules = re.findall(r'([^{}]+)\{([^{}]*)\}', re.sub(r'/\*.*?\*/', '', (S.WEB / 'style.css').read_text(encoding='utf-8'), flags=re.S))
        can = {name for names, rule in rules if 'overflow-wrap:anywhere' in rule for name in names.strip().split(',')}
        self.assertLessEqual({'h1', '.answer', 'h2', 'p', 'li', 'dd', 'th', 'td', 'pre', 'summary', '.button', '.found b'}, can)

    def test_the_page_of_a_very_big_project_stays_small(self):
        entries = [algorithm(f'MADE-UP-{n}') for n in range(80)]
        for n, entry in enumerate(entries): entry['evidence']['occurrences'] = [{'location': f'components/part-{m % 9}/internal/service/handler_{m}_support.go', 'line': n + 1} for m in range(150)]
        site, files = made((SOURCE, entries))
        page = files['projects/right/index.html']
        self.assertEqual(sum(map(len, site.projects[0].new.algorithms.values())), 12_000)
        self.assertLess(len(page), 1_000_000); self.assertEqual(page.count(b'<details>'), 80)
        # What does not stand there is told: 150 files, 3 at once, 30 after a click.
        self.assertEqual(page.decode().count('and 147 more files'), 80); self.assertEqual(page.decode().count('The other 117 stand in the CycloneDX file.'), 80)

    def test_a_list_without_an_algorithm_is_for_readers_and_not_for_search_engines(self):
        site, files = made((SOURCE, [library('golang.org/x/crypto', '0.40.0')]), (PACKAGE, [algorithm('SHA-256', 'a.rpm!/x')]))
        self.look(files)
        page, other = (Read(files[f'projects/{key}/index.html'].decode()) for key in ('right', 'package'))
        self.assertEqual((page.meta('robots'), other.meta('robots')), (['noindex'], []))
        self.assertEqual(re.findall('<loc>.*/projects/(.*)/</loc>', files['sitemap.xml'].decode()), ['package'])
        self.assertIn('projects/right/', Read(files['index.html'].decode()).all('a', 'href'))
        self.assertIn('The tables below name no algorithm and 1 library.', page.plain())
        for text in (page.meta('description')[0], json.loads(page.facts[-1])[0]['description']): self.assertIn('no algorithm', text); self.assertNotRegex(text, r', ,|: ,|  |, each')

    def test_only_the_newest_list_counts_and_every_one_can_be_loaded(self):
        site, files = made((SOURCE, [algorithm('MD5')], '1.9'), (SOURCE, [algorithm('SHA-256')], '1.10'))
        self.assertEqual(sorted(site.algorithms), ['SHA-256'])
        page = Read(files['projects/right/index.html'].decode())
        self.assertEqual([one['version'] for one in json.loads(page.facts[-1] or page.facts[0])], ['1.10', '1.9'])
        self.assertEqual([to for to in page.all('a', 'href') if to.endswith('.json')], ['../../lists/right/1.10/right.cbom.json'] * 2 + ['../../lists/right/1.9/right.cbom.json'])

    def test_the_commands_for_a_reader_who_comes_later(self):
        facts = {k: v for k, v in facts_of(SOURCE).items() if k != 'tag'} | {'branch': 'main'}
        clone, scan = 'git clone --depth 1 https://github.com/some/right', 'npx qnsqy-cbom scan right --target-version main-aaaaaaa'
        new = ['git init right', 'git -C right fetch --depth 1 https://github.com/some/right ' + 'a' * 40, 'git -C right checkout FETCH_HEAD', scan]
        self.assertEqual(S.to_type([clone, scan], facts), new)
        # The library may have them already, and a tag stays where it is.
        self.assertEqual(S.to_type(new, facts), new)
        self.assertEqual(S.to_type([clone, scan], facts_of(SOURCE)), [clone, scan])
        inside, outside = ['cd right', 'npx qnsqy-cbom scan backend --target-name backend '], ['npx qnsqy-cbom scan right/backend --target-name backend ']
        self.assertEqual(S.to_type([clone, *inside], {**facts, 'folder': 'backend'}), [*new[:3], *outside]); self.assertEqual(S.to_type([*new[:3], *outside], {**facts, 'folder': 'backend'}), [*new[:3], *outside])
        self.assertEqual(S.to_type(['git clone x', *inside], {**facts_of(SOURCE), 'folder': 'backend'}), ['git clone x', *outside])

    def test_the_versions_of_a_protocol_stand_in_one_place(self):
        for name, versions, said in (('TLS', ['1.0', '1.1', '1.2', '1.3'], 'TLS 1.0 to 1.3'), ('TLS', ['1.1', '1.2', '1.3'], 'TLS 1.1 to 1.3'), ('TLS', ['1.2', '1.3'], 'TLS 1.2 and 1.3'), ('TLS', ['1.0', '1.2', '1.3'], 'TLS 1.0, 1.2 and 1.3'), ('SSL', ['3.0'], 'SSL 3.0'), ('SSH', [], 'SSH'), ('X', ['1', '2', '3'], 'X 1, 2 and 3')):
            self.assertEqual(S.with_versions(name, versions), said)
        def setting(n, name, version=None): return {**T.entry(f'p{n}', name, f'{n}.go'), 'cryptoProperties': {'assetType': 'protocol', 'protocolProperties': {'type': 'tls', **({'version': version} if version else {})}}}
        page = Read(made((SOURCE, [algorithm('SHA-256'), *(setting(n, *x) for n, x in enumerate((('TLS 1.2 settings: a',  '1.2'), ('TLS 1.0 settings: b', '1.0'), ('TLS 1.1 settings: b', '1.1'), ('TLS 1.2 settings: b', '1.2'), ('TLS settings: c',))))]))[1]['projects/right/index.html'].decode())
        self.assertEqual(field(page, 'Protocols'), 'TLS 1.0 to 1.2')

    def test_a_folder_with_something_else_is_not_touched(self):
        _, files = made((SOURCE, [algorithm('SHA-256')]))
        with tempfile.TemporaryDirectory() as t:
            foreign, own, way = pathlib.Path(t, 'foreign'), pathlib.Path(t, 'own'), pathlib.Path(t, 'way')
            foreign.mkdir(); (foreign / 'index.html').write_text('x')
            with self.assertRaises(L.Stop): S.write(files, foreign)
            self.assertEqual([x.name for x in foreign.iterdir()], ['index.html'])
            S.write(files, own); (own / 'projects' / 'old').mkdir()
            way.symlink_to(own)
            with self.assertRaises(L.Stop): S.write(files, way)
            S.write(files, own)
            self.assertEqual({str(x.relative_to(own)): x.read_bytes() for x in own.rglob('*') if x.is_file()}, files); self.assertFalse((own / 'projects' / 'old').exists())
            for at in ('../x.html', '/x/index.html', 'projects/../index.html', 'projects/a b/index.html', 'x.js', 'lists/a/../b.cbom.json', 'index.html\n', 'lists/right/../right.cbom.json'):
                with self.assertRaises(L.Stop): S.write({**files, at: b'x'}, own)


class Whole(Page):
    """The site of this library."""
    maxDiff = 4000

    @classmethod
    def setUpClass(cls):
        cls.site = S.Site(L.load())
        cls.files = {at: content if isinstance(content, bytes) else content.read_bytes() for at, content in S.everything(cls.site).items()}
        cls.pages = {at: Read(text.decode('utf-8')) for at, text in cls.files.items() if at.endswith('.html')}
        cls.read()

    @classmethod
    def read(cls):
        """The newest lists once more, from the files themselves: what a page says has to be true there."""
        cls.held = {p.key: [c for key, *_ in p.new.files for c in json.loads((p.new.folder / f'{key}.cbom.json').read_text(encoding='utf-8'))['components']] for p in cls.site.projects}
        words = json.loads((S.WEB / 'about.json').read_text(encoding='utf-8'))
        cls.about, cls.further = words['projects'], words['further']

    def shown(self, p, c):
        """The places of an entry that count on the page of its project."""
        return [o for o in L.spots(c) if not re.search(L.LATER, o.get('additionalContext') or '')] if p.new.image else L.Places(p.new.p, p.new.facts).real(c)

    def table(self, text, title):
        """The names in the first column of a table on a page of the repository."""
        part = re.search(rf'^## {re.escape(title)}\n([\s\S]*?)(?=^## |\Z)', text, re.M)
        return [html.unescape(re.sub(r'\\(.)', r'\1', row.split(' | ')[0].removeprefix('| '))) for row in part[1].split('\n') if row.startswith('| ')][1:] if part else []

    def test_every_page_has_its_form_and_every_link_leads_somewhere(self):
        self.look(self.files)

    def test_another_run_gives_the_same_bytes(self):
        with tempfile.TemporaryDirectory() as t:
            to = pathlib.Path(t, 'site')
            subprocess.run([sys.executable, '-I', str(HERE / 'site.py'), str(to)], check=True, capture_output=True, timeout=120)
            self.assertEqual({str(x.relative_to(to)): x.read_bytes() for x in to.rglob('*') if x.is_file()}, self.files)

    def test_titles_and_descriptions(self):
        those = {at: page for at, page in self.pages.items() if at != '404.html'}
        for name in ('description', 'og:title'):
            count = collections.Counter(page.meta(name)[0] for page in those.values())
            self.assertEqual([text for text, n in count.items() if n > 1], [], name)
        for at, page in those.items():
            self.assertEqual(page.meta('og:title')[0], page.of['title'], at)
            self.assertTrue(20 < len(page.of['title']) < 130 and 60 < len(page.meta('description')[0]) < 330, (at, page.of['title'], page.meta('description')))
        for p in self.site.projects:
            page = self.pages[p.address + 'index.html']
            for text in (page.of['title'], page.meta('description')[0]): self.assertIn(p.name, text); self.assertIn(p.new.shown, text)

    def test_no_page_is_almost_empty(self):
        hidden = {'404.html', *(p.address + 'index.html' for p in self.site.projects if not p.new.algorithms)}
        self.assertEqual({at for at, page in self.pages.items() if page.meta('robots')}, hidden)
        for at in self.pages.keys() - hidden:
            main = re.search('<main.*</main>', self.pages[at].text, re.S)[0]
            self.assertGreater(len(re.sub('<[^>]*>', ' ', main).split()), 60, at)

    def test_the_sitemap_names_every_page(self):
        rows = list(xml.etree.ElementTree.fromstring(self.files['sitemap.xml'].decode()))
        name = '{http://www.sitemaps.org/schemas/sitemap/0.9}'
        self.assertEqual(sorted(row.find(name + 'loc').text for row in rows), sorted(S.HOME + at.removesuffix('index.html') for at, page in self.pages.items() if not page.meta('robots')))
        for row in rows: self.assertRegex(row.find(name + 'lastmod').text, r'\A\d{4}-\d\d-\d\d\Z')
        self.assertIn(f'Sitemap: {S.HOME}sitemap.xml', self.files['robots.txt'].decode())

    def test_every_list_has_its_facts_for_a_search_of_data(self):
        found = []
        for page in self.pages.values():
            for one in (one for facts in page.facts if facts.startswith('[') for one in json.loads(facts)):
                self.assertEqual((one['@type'], one['license'], one['@context']), ('Dataset', S.LICENSE, 'https://schema.org'))
                self.assertTrue(50 <= len(one['description']) <= 5000 and one['name'] and one['version'])
                self.assertEqual([one['@id']], [file['contentUrl'] for file in one['distribution']])
                found.append(one['@id'])
        self.assertEqual(sorted(found), sorted(S.HOME + urllib.parse.quote(at) for at in self.files if at.startswith('lists/')))
        self.assertEqual(sorted('lists/' + str(x.relative_to(L.LISTS)) for x in L.LISTS.rglob('*.cbom.json')), sorted(at for at in self.files if at.startswith('lists/')))

    def test_the_site_says_the_same_as_the_repository(self):
        for p in self.site.projects:
            page = self.pages[p.address + 'index.html']
            if not p.new.image:
                self.assertEqual(sorted(self.table(p.new.page, 'Algorithms')), sorted(p.new.algorithms), p.key)
                self.assertEqual(sorted(self.table(p.new.page, 'Libraries of cryptography')), sorted(name for name, *_ in p.new.libraries), p.key)
            # What the repository says on the limits of a list, the site says in the same words, and what stands between two backticks there is code here.
            own = re.search(r'^\*\*\[.*\*\* is the list as a CycloneDX [\d.]+ file\. (.*)$', p.new.page, re.M)
            self.assertEqual(own is None, p.new.image, p.key)
            own = [] if p.new.image or any(S.FROM_A_VARIABLE.fullmatch(c['name']) for _, c in p.new.entries) else [own[1].replace('everything in it.', 'everything in the file.')]
            # Only that private keys and signatures are not in the file either is told on the site alone.
            for sentence in own: self.assertIn(html.unescape(re.sub(r'(?<=The file has all of )it(?:, and also|(?=\.))', lambda m: 'that, except for private keys, signatures and what else we leave out' + ('. It also has' if 'also' in m[0] else ''), sentence)[1:].replace('`', '')), page.plain(), p.key)
            for sentence in p.new.reading: self.assertIn(html.unescape(sentence.split(' So do ')[-1].replace('`', '')), page.plain(), p.key)
            self.assertNotIn('`', page.text, p.key); self.assertNotIn('tables below leave out is', page.plain(), p.key)
            for name, (versions, _) in list(p.new.held.items())[:12]:
                if len(versions) < 8: self.assertIn(re.sub(r'\s+', ' ', f'{name} {S.listed(versions)}'.strip()), re.split('About th(?:is list|ese lists)', page.plain())[0], (p.key, name))
            there, here = re.search(r'^Make it yourself:\n\n```\n(.*?)```$', p.new.page, re.M | re.S)[1], self.commands(page)
            # For a branch the commands of git may be others, because they fetch the commit, and a folder is scanned from outside. The rest is the same.
            if {'branch', 'folder'} & set(p.new.facts): there, here = (x[x.index(' --target-name '):] for x in (there, here))
            self.assertEqual(here, there, p.key)
            # Where the repository tells where the list of a program ends, the site tells what the list holds and where the rest stands.
            for there, here in (('that OpenSSL brings from 3.5 on', 'What a version brings stands in the release notes of OpenSSL, such as '), ('a module of a Go program that has no release', 'The go.mod of the program names all of them.')): self.assertEqual(there in p.new.page, here in page.plain(), p.key)
        front = (REPOSITORY / 'README.md').read_text(encoding='utf-8')
        rows = dict(re.findall(r'^\| \[(.*?)\]\(.*?\) \| .*? \| (.*) \|$', front.split('\n## Lists that name a post-quantum algorithm\n')[1].split('\n## ')[0], re.M))
        self.assertEqual(rows, {p.name: ', '.join(sorted(found, key=L.natural)) for p, found in self.site.quantum.of(True).items()})

    def test_every_page_speaks_about_the_lists(self):
        """A source can name what its list lacks. So no page says that a source names none, or how many of them name something, and none says what the tool lacks."""
        never = re.compile(r'(?i)none is named|is named there|\bsources? names? (?!an?\b|(?:one|it) at a place that is not in )|\d projects? names? it|source of \d+ projects|(?:it|they) holds? \d|by itself|by themselves|not in this list yet|not see|cannot tell|the tool (?:finds|looks|found alg)|could not be placed')
        for at, page in self.pages.items():
            for text in (page.plain(), *page.meta('description')):
                text = re.sub(r'(?i)\blists? of (?:at least )?[\d,]+(?: of [\d,]+)? (?:sources?|packages and images) names?\b', '', text)
                self.assertIsNone(never.search(text), (at, never.search(text)))
        for p in self.site.projects:
            said = field(self.pages[p.address + 'index.html'], 'Post-quantum')
            if not p.new.quantum: self.assertRegex(said, r'\AThe lists? names? (none|no such algorithm, but .*?|(one|some) only (in|without) .*?)\. (.*?\. )?((The|Elsewhere the) (source|package|program|images?) can still (name|hold) one|The source names one at a place that is not in the list: )', p.key)
        for t in (self.site.quantum, *self.site.algorithms.values(), *self.site.libraries.values()): self.assertRegex(self.pages[t.address + 'index.html'].plain(), r'\? The (list of (at least )?1 of [\d,]+ (sources|packages and images) names|lists of (at least )?[\d,]+ of [\d,]+ (sources|packages and images) name) it\.', t.name)

    # Seven sentences of the first build were not true on some of their pages. Each of these tests reads every page.

    def test_none_means_none_in_the_whole_file(self):
        """The tables leave out places such as tests. A sentence on the list has to hold there too."""
        wrong = [(at, 'names none') for at, page in self.pages.items() if not at.startswith('projects/') for text in (page.plain(), *page.meta('description')) if re.search(rf'\bnames? none\b(?! {ONLY})', text)]
        for p in self.site.projects:
            page, held = self.pages[p.address + 'index.html'], self.held[p.key]
            # The name of a setting has the name of its file in it, and that names no algorithm.
            after = [c for c in held if L.kind(c) not in ('library', 'protocol') and (L.after_quantum(c) or AFTER.search(c['name']))]
            for name, those in (('Post-quantum', after), ('Libraries', [c for c in held if L.kind(c) == 'library'])):
                said, found = field(page, name), {c['name'] for c in those}
                if re.search(r'\bnames? (none|no such algorithm)\b', said) and found: wrong.append((p.key, name, sorted(found)[:3]))
                only = re.search(r'\bnames? (?:one|some) only .*?: (.*?)\.(?= [A-Z]|$)', said)
                if only and (len(only[1].split(', ')) != len({c['name'] for c in those if L.label(c)}) or any(self.shown(p, c) for c in those)): wrong.append((p.key, name, only[0]))
            # An empty field on the start page means the same: whatever the file has, it stands in tests and such places.
            if not p.new.quantum and any(self.shown(p, c) for c in after): wrong.append((p.key, 'start page'))
        self.assertEqual(wrong, [])

    def test_a_call_without_a_name_is_told_as_one(self):
        """The list does not name these algorithms. Whether the code, a setting or a key settles them it does not say, and so no page says it."""
        wrong = [(at, m[0]) for at, page in self.pages.items() for text in (page.plain(), *page.meta('description'))
                 for m in re.finditer(r'(?i)\bat run time|while (?:it|the program) runs|chooses the algorithm', text.replace('Unknown (chosen at run time)', ''))]
        for p in self.site.projects:
            page, n, variable = self.pages[p.address + 'index.html'], 0, set()
            for c in self.held[p.key] if p.source else ():
                places = [(o['location'], o.get('line')) for o in self.shown(p, c) if o.get('symbol')] if c['name'] == L.CHOSEN or S.FROM_A_VARIABLE.fullmatch(c['name']) else []
                if c['name'] == L.CHOSEN: n += len(places)
                else: variable |= set(places)
            n += len(variable)
            if field(page, 'Not named') != (f'The list has {n:,} place{"s" if n > 1 else ""} whose algorithm it does not name.' if n else ''): wrong.append((p.key, n, field(page, 'Not named')))
            if ('Calls whose algorithm the list does not name' in page.plain()) != (n > 0): wrong.append((p.key, 'the table'))
        self.assertEqual(wrong, [])

    def test_groups_for_tls_stand_with_the_files_that_have_them(self):
        """What a file sets holds for what it sets up, and not for the whole project. So the page names the file, and it still tells what a library offers elsewhere."""
        wrong = [(at, 'these groups') for at, page in self.pages.items() if 'these groups' in page.plain()]
        for p in self.site.projects:
            said, at = field(self.pages[p.address + 'index.html'], 'Post-quantum'), collections.defaultdict(set)
            for c in self.held[p.key]:
                if p.source and L.kind(c) == 'algorithm' and S.GROUP.fullmatch(c['name']):
                    for o in self.shown(p, c): at[(p.new.facts['folder'] + '/' if 'folder' in p.new.facts else '') + o['location']].add(c['name'])
            # Where a curve stands with its ECDHE, somebody has set groups for TLS.
            sets = [file for file, names in at.items() if any(name.startswith('ECDHE-') for name in names)]
            told = re.search(r' For TLS it shows groups in (\S+)(?: and (\d+) more files?)?: (.*?)\.(?= [A-Z])', said)
            if p.new.quantum: continue
            if not told:
                if sets: wrong.append((p.key, sets))
                continue
            names, files = set(told[3].split(', ')), int(told[2] or 0) + 1
            if not at[told[1]] & names or files == 1 and not names <= at[told[1]] or not names <= set().union(*at.values()) or not len(sets) <= files <= len(at) or not {name for file in sets for name in at[file]} <= names: wrong.append((p.key, told[0]))
            if offers(self.about[p.key][1:]) and not said.endswith(' for TLS when no list of groups is set.'): wrong.append((p.key, 'nothing on what a library offers'))
        self.assertEqual(wrong, [])

    def test_a_page_tells_of_go_openssl_or_java_only_what_the_project_gets(self):
        """KubeEdge asks for Go 1.23. A newer Go keeps the defaults of that version for it (go.dev/doc/godebug), and the hybrid came with 1.24."""
        wrong = []
        for p in self.site.projects:
            said, fits = field(self.pages[p.address + 'index.html'], 'Post-quantum'), offers(self.about[p.key][1:])
            told = [name for name, words in S.BY_ITSELF.items() if words in said]
            alone = re.search(r'\bnames? (none|(one|some) only )', said) and 'a librar' not in said and 'names librar' not in said
            if told != ([name for name in S.BY_ITSELF if name in fits] if alone else []): wrong.append((p.key, told, self.about[p.key][1:]))
        self.assertEqual(wrong, [])

    def test_a_number_says_what_it_counts(self):
        """The file of a source has more names than its page. A number for the list is that of the file, and another one says what it counts."""
        wrong, less = [], (ONLY, 'without files that a later layer replaces', 'outside of files that a later layer replaces')
        def number(x): return int((x or '0').replace(',', ''))
        for p in self.site.projects:
            page, names = self.pages[p.address + 'index.html'], names_in(self.held[p.key])
            rows = len(re.findall('<tbody id="in-', re.search('<section id="algorithms">.*?</section>|$', page.text, re.S)[0]))
            description = page.meta('description')[0]
            answer = html.unescape(re.sub('<[^>]*>', '', re.search('<p class="answer">(.*?)</p>', page.text, re.S)[1])).replace('\xa0', ' ')
            for text in (answer, description):
                m = re.search(r'(?:([\d,]+) algorithms?|no algorithm)\b', text)
                if not m: wrong.append((p.key, text[:90], len(names))); continue
                of_page = 'The tables below name' in text and not p.new.image
                if number(m[1]) != (rows if of_page else len(names)) and not any(words in text for words in less): wrong.append((p.key, text[:90], len(names)))
                if any(words in text for words in less) and not p.new.image and number(m[1]) != rows: wrong.append((p.key, text[:90], rows))
            for one in json.loads(page.facts[-1] or page.facts[0]):
                file = L.LISTS / urllib.parse.unquote(one['@id'].removeprefix(S.HOME + 'lists/'))
                v = next(v for v in p.versions if v.folder == file.parent)
                held = json.loads(file.read_text(encoding='utf-8'))['components']
                every, some = names_in(held), names_in(c for c in held if [o for o in L.spots(c) if not re.search(L.LATER, o.get('additionalContext') or '')] and v.image or not v.image and L.Places(v.p, v.facts).real(c))
                m = re.search(r': (?:([\d,]+) algorithms?|no algorithm)(?:, ([\d,]+) of them outside of )?', one['description'])
                if not m or (number(m[1]), number(m[2]) if m[2] else len(every)) != (len(every), len(some)): wrong.append((p.key, one['description'][:110], len(every), len(some)))
        # How many lists have a name, places such as tests included.
        have = {'algorithms': collections.defaultdict(set), 'libraries': collections.defaultdict(set)}
        for p in self.site.projects:
            for c in self.held[p.key]:
                what = L.label(c)
                if not what: continue
                if what[0] == 'algorithm': some, sort, families = {row for row, _ in L.rows_of(c)}, 'algorithms', S.FAMILIES
                elif what[0] == 'library': some, sort, families = {L.library_of(c)[0]}, 'libraries', S.BRANDS
                else: continue
                for name in {x for one in some for x in (one, *S.family(one, families))}: have[sort][name].add(p)
                if what[0] == 'algorithm' and L.after_quantum(c): have['algorithms']['post-quantum cryptography'].add(p)
        for t in (self.site.quantum, *self.site.algorithms.values(), *self.site.libraries.values()):
            m = re.search(r'\? The lists? of (at least )?([\d,]+) of [\d,]+ (sources|packages and images) names? it\.', self.pages[t.address + 'index.html'].plain())
            n = sum(p.source == (m[3] == 'sources') for p in have['libraries' if t.sort == 'libraries' else 'algorithms'][t.name])
            if not m or not (number(m[2]) < n if m[1] else number(m[2]) == n): wrong.append((t.address, m and m[0], n))
        for sort in have:
            page = self.pages[f'{sort}/index.html']
            m = re.search(r'The lists of [\d,]+ sources name (at least )?([\d,]+) ', page.plain())
            n = sum(any(p.source for p in those) and name != 'post-quantum cryptography' and not (name in getattr(self.site, sort) and not getattr(self.site, sort)[name].named) for name, those in have[sort].items())
            if not (number(m[2]) < n if m[1] else number(m[2]) == n): wrong.append((sort, m[0], n))
            if ONLY not in page.meta('description')[0]: wrong.append((sort, page.meta('description')[0][:90]))
        self.assertEqual(wrong, [])

    def commands(self, page): return html.unescape(re.sub('<[^>]*>', '', re.search(r'<section id="make">.*?<code>(.*?)</code></pre>', page.text, re.S)[1]))

    def test_the_commands_fetch_what_the_list_was_made_from(self):
        """A branch moves on. Whoever types the commands next month has to get the commit, the tag or the image of the list."""
        wrong = []
        for p in self.site.projects:
            facts, lines = p.new.facts, self.commands(self.pages[p.address + 'index.html'])
            if 'images' in facts: right = all(lines.count('sha256:' + i['sha256']) == 2 for i in facts['images'])
            elif 'package' in facts: right = f"/releases/download/{urllib.parse.quote(facts['tag'])}/{facts['package']}" in lines
            elif 'tag' in facts: right = f"git clone --depth 1 --branch {facts['tag']} " in lines
            else: right = re.search(rf"(?m)^git -C \S+ fetch --depth 1 {re.escape(L.address(facts['repo']))} {facts['commit']}\ngit -C \S+ checkout FETCH_HEAD$", lines) and 'git clone' not in lines
            # npx stops in the folder of a project that asks for pnpm, as ThunderID does. So no command goes in there.
            if not right or re.search('(?m)^cd ', lines): wrong.append((p.key, lines.split('\n')[0]))
        self.assertEqual(wrong, [])

    def test_a_number_stays_in_one_line_with_what_it_counts(self):
        alone = [(name, m[0]) for name, page in self.pages.items() for text in re.findall(r'<p(?: class="answer")?>(.*?)</p>', page.text, re.S) if (m := re.search(r'\d (?:algorithm|librar|certificate|public key|container image|list|source|project|place)\w*', text))]
        self.assertEqual(alone, [])

    def test_no_page_promises_a_line_for_every_place(self):
        """A certificate stands in a list as a file without a line, and so does a program in a package."""
        wrong = [(at, m[0]) for at, page in self.pages.items() for text in (page.plain(), *page.meta('description'), *page.facts)
                 for m in re.finditer(r'(?i)\b(?:file|version|places?|each)\b[^.:]{0,20}\b(?:and|with(?: its)?|its) lines?\b|\bits place in the code', text.replace('is a file, most often with its line.', ''))]
        places = [place for page in self.pages.values() for place in re.findall(r'<div class="at">(.*?)</div>', page.text, re.S)]
        self.assertEqual((wrong, [place for place in places if '<b>' not in place]), ([], []))
        # "Most often" is right too: of the links into a source more lead to a line than to a file alone, and both are there.
        to = [x for page in self.pages.values() for x in page.all('a', 'href') if re.match(r'https://github\.com/[^/]+/[^/]+/blob/[0-9a-f]{40}/', x)]
        self.assertTrue(0 < sum('#L' not in x for x in to) < len(to) / 10)

    def test_the_numbers_add_up(self):
        for sort, word in (('algorithms', 'algorithm'), ('libraries', 'librar(?:y|ies)')):
            page = self.pages[f'{sort}/index.html']; said = page.plain()
            named, more, rest, rows = (int((re.search(form, said) or [0, '0'])[1].replace(',', '')) for form in (rf'The lists of \d+ sources name (?:at least )?(\d+) {word}', r'The lists of packages and images name (\d+) more\.', r'(\d+) rows? gathers? ', r'Together these are the ([\d,]+) rows below\.'))
            self.assertEqual((named + more + rest, rows), (rows, len(getattr(self.site, sort)))); self.assertEqual(len(re.findall('<th class="n" scope="row">', page.text)), rows)
            self.assertRegex(page.meta('description')[0], rf'\b{named + more} {word}')
        self.assertIn('The names are ML-KEM, ML-DSA and SLH-DSA, alone or in a hybrid', self.pages['post-quantum/index.html'].plain()); self.assertIn('ML-KEM, ML-DSA and SLH-DSA', self.pages['post-quantum/index.html'].text.split('</title>')[0])

    def test_every_algorithm_and_library_has_the_projects_of_the_index(self):
        # INDEX.md is written from the same lists in another way.
        names, _, found = L.gathered(L.load())
        self.assertEqual(names, {p.key: p.name for p in self.site.projects})
        self.assertEqual(sorted(names), sorted(p['key'] for p in L.load()['projects'] if L.lists(p['key'])))
        for topics, sorts in ((self.site.libraries, ('library',)), (self.site.algorithms, ('quantum', 'other'))):
            rows = {row for source in (True, False) for sort in sorts for row in found[source, sort] if not S.ONLY_A_FILE.fullmatch(row)}
            self.assertLessEqual(rows, set(topics))
            for t in topics.values():
                for source in (True, False): self.assertEqual({p.key for p in t.of(source)}, {key for sort in sorts for row in (t.name, *t.members) for key in found[source, sort].get(row, ())}, t.name)

    def test_the_start_page_has_a_row_for_each_project(self):
        page = self.pages['index.html']
        self.assertEqual(page.text.count('<th class="n" scope="row"'), len(self.site.projects))
        for p in self.site.projects: self.assertIn(p.address, page.all('a', 'href'), p.key)
        # One number of projects everywhere, and the rows above it are explained.
        n, more = len({p.new.facts['repo'] for p in self.site.projects}), len(self.site.projects)
        for text in (page.of['title'], page.meta('description')[0]): self.assertIn(f'{n} open-source projects', text)
        self.assertIn(f'All projects {n} ', page.plain())
        if more > n: self.assertRegex(page.plain(), r'(has|have) two rows\.'); self.assertNotRegex(page.plain(), rf'\b{more} (rows|projects|open-source)')
        # Without JavaScript the table stands there too: nothing in it waits for the script.
        self.assertIn('The search field needs JavaScript.', page.plain())

    def test_the_words_on_the_projects(self):
        self.assertEqual(list(self.about), sorted(p['key'] for p in L.load()['projects']))
        for key, (words, *tls) in self.about.items():
            self.assertTrue(3 <= len(words) <= 40 and words.isascii() and not words.endswith('.'), key)
            self.assertEqual([x.split(' ')[0] for x in tls], [name for name in S.BY_ITSELF if name in ' '.join(tls)], key)
            # A program keeps what the Go in its go.mod does. So "Go" stands there with that version.
            for x in tls: self.assertRegex(x, r'\A(Go 1\.\d\d|OpenSSL|Java)\Z', key)

    def test_a_place_that_we_looked_up_is_one_of_the_list_that_stands_here(self):
        """Somebody has looked at each place in the version of the list. For a newer one, or when the list names one itself, somebody has to look again."""
        by, again = {p.key: p for p in self.site.projects}, []
        for x in self.further:
            p, note = by.get(x['project']), f"{x['project']}: look in its source for {x['name']}, then change its entry under \"further\" in tools/web/about.json or take it away"
            if not p or p.new.facts.get('commit') != x['commit'] or any(AFTER.search(c['name']) and (self.shown(p, c) or any(o['location'] == x['file'] for o in L.spots(c))) for c in self.held[p.key] if L.kind(c) == 'algorithm'): again.append(note)
        self.assertEqual(again, [])
        self.assertEqual([x['project'] for x in self.further], sorted(x['project'] for x in self.further))
        # And every sentence on them leads to them, or names each one with its place.
        to = {x['project']: f"{L.address(by[x['project']].new.facts['repo'])}/blob/{x['commit']}/{x['file']}#L{x['line']}" for x in self.further}
        page, n = self.pages['post-quantum/index.html'], len(to)
        self.assertEqual(field(page, 'More sources'), f'At least {n} more sources name one at a place that is not in their list: ' + ', '.join(p.name for p in self.site.projects if p.key in to)) if n > 1 else None
        self.assertLessEqual({f'more-{key}' for key in to}, set(page.ids)); self.assertEqual(sorted(x for x in page.all('a', 'href') if x in to.values()), sorted(to.values()))
        for p in by.values():
            mine = self.pages[p.address + 'index.html']
            self.assertEqual('The source names one at a place that is not in the list: ' in mine.plain(), p.key in to, p.key)
            if p.key in to: self.assertIn(to[p.key], mine.all('a', 'href'))
        if n: self.assertIn(f'The source can still name one (at least {n} do), and ', self.pages['index.html'].plain()); self.assertIn('post-quantum/#more', self.pages['index.html'].all('a', 'href'))
        for at, name in (('algorithms/ml-kem/', AFTER), ('algorithms/x25519mlkem768/', re.compile('X25519MLKEM768'))):
            count = len({x['project'] for x in self.further if name.fullmatch(x['name']) or name is AFTER and 'KEM' in x['name']})
            if count > 1: self.assertIn(f' At least {count} more sources name it at a place that is not in their list.', self.pages[at + 'index.html'].plain())

    def test_the_example_for_tls_fits_the_language(self):
        """The files on a page tell the language: who has Go or Java as the example has files of it, and who has only OpenSSL is not written in one of the two."""
        ends = {'Go': ('.go', 'go.mod', 'go.sum'), 'Java': ('.java', '.kt', '.scala', '.gradle', '.kts', 'pom.xml', '.properties')}
        for p in self.site.projects:
            if not p.source: continue
            v = p.new
            files = {x.folder + x.file for places in (*v.algorithms.values(), *v.calls.values(), *(row[-1] for row in (*v.libraries, *v.settings))) for x in places}
            count = {name: sum(file.endswith(end) for file in files) for name, end in ends.items()}
            for name in ends:
                if name in p.tls: self.assertGreater(count[name], 0, (p.key, name))
            if p.tls == ['OpenSSL']: self.assertLess(max(count.values()), max(3, len(files) / 2), (p.key, count, len(files)))

    def test_our_own_words(self):
        for file in (HERE / 'site.py', HERE / 'test_site.py', *S.WEB.iterdir(), REPOSITORY / '.github' / 'workflows' / 'pages.yml'):
            text = file.read_text(encoding='utf-8')
            self.assertNotIn('\u2013', text, file.name); self.assertNotIn('\u2014', text, file.name)
        for at in ('index.html', 'algorithms/index.html', 'libraries/index.html', 'post-quantum/index.html', '404.html'):
            self.assertNotRegex(self.pages[at].plain().replace('A source can name one that its list does not have.', ''), r'(?i)\b(weak|insecure|broken|vulnerable|outdated|deprecated|unsafe|dangerous|risk\w*|best|leading|star us|does not have|do not have)\b', at)
        for at, page in self.pages.items(): self.assertNotRegex(page.plain(), r'(?i)does not (use|have|support) ', at)

    def test_a_link_into_the_repository_leads_to_a_file_there(self):
        for at in {to for page in self.pages.values() for to in page.all('a', 'href') if to.startswith(S.REPO + '/') and not to.startswith(S.REPO + '/issues/')}:
            path = re.fullmatch(r'/(?:blob|tree)/main/(.+)', urllib.parse.unquote(at.removeprefix(S.REPO)))
            self.assertTrue(path and (REPOSITORY / path[1]).exists(), at)

    def test_a_link_to_a_form_leads_to_that_form(self):
        forms = {at: urllib.parse.parse_qs(urllib.parse.urlsplit(to).query, strict_parsing=True) for at, page in self.pages.items() for to in page.all('a', 'href') if to.startswith(S.REPO + '/issues/') and not to.startswith(S.ADD)}
        self.assertEqual(sorted(forms), sorted(self.pages)); self.assertIn(S.ADD, self.pages['index.html'].all('a', 'href'))
        for name in {S.ADD.partition('template=')[2], *(form['template'][0] for form in forms.values())}: self.assertTrue((REPOSITORY / '.github' / 'ISSUE_TEMPLATE' / name).is_file(), name)
        # The form of a project knows its page already.
        self.assertIn('\n    id: page\n', (REPOSITORY / '.github' / 'ISSUE_TEMPLATE' / 'change-a-list.yml').read_text(encoding='utf-8'))
        self.assertEqual({at: form['page'] for at, form in forms.items() if 'page' in form}, {p.address + 'index.html': [f'{S.REPO}/tree/main/{urllib.parse.quote(p.new.at)}'] for p in self.site.projects})


class Workflow(unittest.TestCase):
    def test_it_has_small_rights_and_fixed_actions(self):
        text = (REPOSITORY / '.github' / 'workflows' / 'pages.yml').read_text(encoding='utf-8')
        uses = re.findall(r'^\s*(?:- )?uses: (.*)$', text, re.M)
        self.assertEqual(len(uses), 3)
        for one in uses: self.assertRegex(one, r'\Aactions/[a-z-]+@[0-9a-f]{40} # v\d+\.\d+\.\d+\Z')
        self.assertRegex(text, r'(?m)^permissions: \{\}$'); self.assertRegex(text, r'(?m)^    branches: \[main\]$')
        self.assertEqual(sorted(re.findall(r'^\s+([a-z-]+): write$', text, re.M)), ['id-token', 'pages'])
        self.assertNotRegex(text, r'pull_request|secrets\.|contents: write|workflow_run|schedule|gh-pages'); self.assertIn('persist-credentials: false', text)
        # Only the job that runs no code of ours has the right to write.
        build, deploy = text.split('\n  deploy:\n')
        self.assertNotIn(': write', build); self.assertNotRegex(deploy, r'(?m)^\s*(- )?run:')

    def test_it_puts_nothing_online_before_a_person_switches_it_on(self):
        text = (REPOSITORY / '.github' / 'workflows' / 'pages.yml').read_text(encoding='utf-8')
        build, deploy = text.split('\n  deploy:\n')
        # Only what stands on "main" is built, whoever starts it, and the two steps on the way to Pages wait for the switch.
        self.assertIn("\n    if: github.ref == 'refs/heads/main'\n", build)
        self.assertRegex(build, r"\n      - if: vars\.WEBSITE == 'on'\n        uses: actions/upload-pages-artifact@"); self.assertEqual(build.count('upload-pages-artifact@'), 1)
        self.assertIn("\n    needs: build\n    if: vars.WEBSITE == 'on'\n", '\n' + deploy)


if __name__ == '__main__':
    unittest.main()
