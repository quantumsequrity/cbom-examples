#!/usr/bin/env python3
"""Tests of library.py with hostile and with broken input. Nothing is fetched and nothing in the library is changed.

  python3 -I tools/test_library.py"""
import contextlib, copy, importlib.util, io, json, pathlib, re, sys, tarfile, tempfile, time, types, unittest, unittest.mock, urllib.error

HERE = pathlib.Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('library', HERE / 'library.py')
L = importlib.util.module_from_spec(spec)
spec.loader.exec_module(L)

TOOL = L.load()['tool']
RIGHT = {'key': 'right', 'name': 'Right', 'repo': 'some/right', 'find': 'release', 'tag': 'v{version}'}
WRONG = {'key': 'wrong', 'name': 'Wrong', 'repo': 'some/wrong', 'find': 'release', 'tag': 'v{version}'}
PRIVATE = '-----BEGIN ' + 'PRIVATE KEY-----'
HOSTILE = ['a|b.go', 'a`b`.go', 'a\nb.go', 'a](https://evil.invalid/x).go', '<img src=x onerror=alert(1)>.go', '![x](https://evil.invalid/x.png).go',
           'a\\|b.go', '$x$.go', '@someone/www.evil.invalid.go', 'https://evil.invalid/a.go', '\u202egnp.go', '**a**_b_~~c~~.go', '&lt;b&gt;.go', '../../../x.go', '[a]: b.go']


def entry(ref, name, where='a.go', kind='algorithm', line=1, **more):
    return {'type': 'cryptographic-asset', 'bom-ref': ref, 'name': name, 'cryptoProperties': {'assetType': kind},
            'evidence': {'occurrences': [{'location': where, 'line': line}]}, **more}


def document(p, version, *entries, tool=TOOL):
    return {'bomFormat': 'CycloneDX', 'specVersion': '1.7',
            'metadata': {'timestamp': '2026-12-30T00:00:00Z', 'component': {'name': p['name'], 'version': version},
                         'tools': {'components': [{'name': 'qnsqy-cbom', 'version': tool['version'], 'hashes': [{'alg': 'SHA-256', 'content': tool['program']}]}]}},
            'components': list(entries)}


def facts_of(p, version, **more):
    return {'version': version, 'repo': p['repo'], 'tag': 'v' + version, 'commit': 'a' * 40, 'date': '2026-12-29', 'made': '2026-12-30', 'tool': TOOL['version'], **more}


def store(root, p, version, doc, facts):
    """Puts a list and its facts where the program looks for them."""
    folder = root / p['key'] / version
    folder.mkdir(parents=True)
    (folder / f"{p['key']}.cbom.json").write_text(json.dumps(doc), encoding='utf-8')
    (folder / 'source.json').write_text(json.dumps(facts), encoding='utf-8')
    return folder


@contextlib.contextmanager
def changed(**new):
    """Functions of the program, exchanged for the time of one test."""
    old = {name: getattr(L, name) for name in new}
    for name, value in new.items(): setattr(L, name, value)
    try: yield
    finally:
        for name, value in old.items(): setattr(L, name, value)


def quiet(f, *args):
    """The answer of a function and what it writes on the screen."""
    out = io.StringIO()
    with contextlib.redirect_stdout(out): got = f(*args)
    return got, out.getvalue()


class Tags(unittest.TestCase):
    BAD = ['v$(touch x)', 'v1.0;id', 'v1.0 ', 'v1 .0', 'v1.0\n', '../v1.0', 'v../1.0', 'v1..0', '--upload-pack=x', '-v1.0', 'v`id`', 'v1.0|x', "v1.0'", 'v1.0"', 'v1.0&x', 'v', '', None, 'v1.0-rc1', 'w1.0', 'v' + '9' * 200]

    def test_a_hostile_tag_is_no_version(self):
        for tag in self.BAD: self.assertIsNone(L.version_of(RIGHT, tag), tag)
        self.assertEqual(L.version_of(RIGHT, 'v1.20.3'), '1.20.3')
        self.assertEqual(L.version_of({**RIGHT, 'tag': 'version/{version}'}, 'version/2026.11.1'), '2026.11.1')
        self.assertEqual(L.version_of({**RIGHT, 'tag': 'REL_{version}', 'version': r'\d+_\d+'}, 'REL_19_0'), '19.0')
        for tag in ('version/../1.0', 'version//1.0', '/version/1.0', 'version/1.0/', 'version/1/0'): self.assertIsNone(L.version_of({**RIGHT, 'tag': 'version/{version}', 'version': r'[\d./]+'}, tag), tag)

    def test_a_hostile_tag_starts_no_program(self):
        def never(*args, **more): raise AssertionError('a program was started')
        with tempfile.TemporaryDirectory() as t, changed(git=never, command=never, api=never, scan=never):
            for tag in filter(None, self.BAD):
                with self.assertRaises(L.Stop): L.one(RIGHT, TOOL, never, pathlib.Path(t), tag)
            for commit in ('main', 'a' * 39, 'a' * 40 + '\n', '--output=x', '$(id)'):
                with self.assertRaises(L.Stop): L.one({**RIGHT, 'find': 'branch', 'branch': 'main'}, TOOL, never, pathlib.Path(t), commit)
            self.assertEqual(list(pathlib.Path(t).iterdir()), [])

    def test_the_newest_release_is_taken(self):
        def releases(path): return [{'tag_name': t, 'draft': False, 'prerelease': pre} for t, pre in (('v1.9.0', 0), ('v1.10.0', 0), ('v2.0.0', 1), ('v$(id)', 0), ('v3.0.0-rc1', 0))]
        with changed(api=releases): self.assertEqual(L.newest(RIGHT), ('1.10.0', 'v1.10.0'))


class Failures(unittest.TestCase):
    def run_main(self, *args):
        old, sys.argv = sys.argv, ['library.py', *args]
        try: return quiet(L.main)
        finally: sys.argv = old

    def test_the_project_may_stand_before_or_after_the_options(self):
        for given in (['newer', 'right', '--matrix', 'm'], ['newer', '--matrix', 'm', 'right'], ['--matrix', 'm', 'newer', 'right']):
            a = L.words(given)
            self.assertEqual((a.command, a.what, str(a.matrix)), ('newer', 'right', 'm'))
        self.assertIsNone(L.words(['newer', '--matrix', 'm']).what)

    def test_a_broken_connection_is_tried_again_and_a_no_is_not(self):
        asked = []
        def broken(request, timeout): asked.append(request.full_url); raise (ConnectionResetError() if len(asked) < 3 else urllib.error.HTTPError(request.full_url, 404, '', {}, io.BytesIO()))
        with changed(time=types.SimpleNamespace(sleep=lambda seconds: None)), unittest.mock.patch('urllib.request.urlopen', broken):
            with self.assertRaisesRegex(L.Stop, '404'): L.ask('https://example.invalid/a')
            self.assertEqual(len(asked), 3)
            with self.assertRaisesRegex(L.Stop, '404'): L.ask('https://example.invalid/a')
            self.assertEqual(len(asked), 4)

    def test_a_project_without_a_release_does_not_stop_the_others(self):
        def releases(path): return [] if 'wrong' in path else [{'tag_name': 'v1.0', 'draft': False, 'prerelease': False}]
        with tempfile.TemporaryDirectory() as t, changed(api=releases, load=lambda: {'tool': TOOL, 'projects': [WRONG, RIGHT]}, ROOT=pathlib.Path(t)):
            out = pathlib.Path(t) / 'matrix'
            code, said = self.run_main('newer', '--matrix', str(out))
            self.assertEqual((code, out.read_text()), (0, 'due=[{"key": "right", "ref": "v1.0", "list": "right"}]\n'))
            self.assertIn('wrong: left out, no release that fits the table', said)

    def test_a_new_program_makes_the_older_lists_again_when_asked(self):
        def releases(path): return [{'tag_name': 'v1.2', 'draft': False, 'prerelease': False}]
        real = L.lists
        with tempfile.TemporaryDirectory() as t, changed(api=releases, load=lambda: {'tool': TOOL, 'projects': [RIGHT]}, ROOT=pathlib.Path(t), LISTS=pathlib.Path(t) / 'lists', lists=lambda key: real(key, L.LISTS)):
            for version in ('1.0', '1.1', '1.2'): store(L.LISTS, RIGHT, version, document(RIGHT, version, entry('a', 'SHA-256')), facts_of(RIGHT, version) | {'tool': '0.9.0' if version != '1.1' else TOOL['version']})
            beside = {k: v for k, v in facts_of(RIGHT, 'main-aaaaaaa').items() if k != 'tag'} | {'branch': 'main', 'commit': 'a' * 40, 'tool': '0.9.0', 'date': '2020-01-01'}
            store(L.LISTS, RIGHT, 'main-aaaaaaa', document(RIGHT, 'main-aaaaaaa', entry('a', 'SHA-256')), beside)
            out = pathlib.Path(t) / 'matrix'
            for more, refs in (((), ['v1.2']), (('--older',), ['v1.2', 'v1.0', 'a' * 40])):
                out.unlink(missing_ok=True)
                code, _ = self.run_main('newer', *more, '--matrix', str(out))
                due = json.loads(out.read_text().removeprefix('due='))
                self.assertEqual((code, [d['ref'] for d in due]), (0, refs))
                self.assertEqual([d['list'] for d in due], ['right', 'right~1', 'right~2'][:len(refs)])
            # The commit of such a list is fetched as a branch, any other commit is refused as before.
            self.assertEqual((L.of_branch(RIGHT, 'a' * 40)['find'], L.of_branch(RIGHT, 'a' * 40)['branch']), ('branch', 'main'))
            for ref in ('b' * 40, 'v1.0', None): self.assertIs(L.of_branch(RIGHT, ref), RIGHT)

    def test_older_lists_come_in_from_jobs_of_their_own(self):
        with tempfile.TemporaryDirectory() as t, changed(LISTS=pathlib.Path(t) / 'library', valid=lambda file, program: None):
            came = pathlib.Path(t) / 'came'
            for n, version in (('', '1.2'), ('~1', '1.0')): store(came / f'list-right{n}', RIGHT, version, document(RIGHT, version, entry('a', 'SHA-256')), facts_of(RIGHT, version))
            store(came / 'list-wrong~1', RIGHT, '9.0', document(RIGHT, '9.0', entry('a', 'SHA-1')), facts_of(RIGHT, '9.0'))
            quiet(L.take, {'tool': TOOL, 'projects': [WRONG, RIGHT]}, came, lambda: 'program', None)
            self.assertEqual(sorted(f.name for f in (L.LISTS / 'right').iterdir()), ['1.0', '1.2'])

    def test_a_scan_that_fails_leaves_nothing_behind_and_says_no_name(self):
        def fetch(p, version, ref, work): (work / 'x').mkdir(); return work, 'x', facts_of(p, version)
        def fails(*args): raise ValueError('secret-name.pem')
        with tempfile.TemporaryDirectory() as t, changed(fetch=fetch, scan=fails, load=lambda: {'tool': TOOL, 'projects': [RIGHT]}):
            code, said = self.run_main('one', 'right', '--ref', 'v1.0', '--tool', '/bin/true', '--out', t)
            self.assertEqual((code, list(pathlib.Path(t).iterdir())), (1, []))
            self.assertEqual(said, 'right: left out, an error of the kind ValueError\n')

    def test_one_bad_list_does_not_stop_the_others(self):
        with tempfile.TemporaryDirectory() as t, changed(LISTS=pathlib.Path(t) / 'library', valid=lambda file, program: None):
            came = pathlib.Path(t) / 'came'
            store(came / 'list-wrong', WRONG, '1.0', document(WRONG, '1.0', entry('a', 'RSA-2048 private key', kind='related-crypto-material')), facts_of(WRONG, '1.0'))
            store(came / 'list-right', RIGHT, '1.0', document(RIGHT, '1.0', entry('a', 'SHA-256')), facts_of(RIGHT, '1.0'))
            # A job that brings a list of another project is not listened to.
            store(came / 'list-wrong', RIGHT, '9.0', document(RIGHT, '9.0', entry('a', 'SHA-1')), facts_of(RIGHT, '9.0'))
            _, said = quiet(L.take, {'tool': TOOL, 'projects': [WRONG, RIGHT]}, came, lambda: 'program', None)
            self.assertEqual(sorted(str(f.relative_to(L.LISTS)) for f in L.LISTS.rglob('*') if f.is_file()), ['right/1.0/right.cbom.json', 'right/1.0/source.json'])
            self.assertIn('1 taken in, 1 left out', said)


class Packages(unittest.TestCase):
    def archive(self, folder, *members):
        """A tar archive with members (name, content) or (name, type, target)."""
        with tarfile.open(folder / 'a.tar.gz', 'w:gz') as tar:
            for name, *what in members:
                m = tarfile.TarInfo(name)
                if len(what) == 1: m.size = len(what[0]); tar.addfile(m, io.BytesIO(what[0]))
                else: m.type, m.linkname = what; tar.addfile(m)
        return folder / 'a.tar.gz'

    def test_nothing_gets_out_of_the_folder_of_a_package(self):
        with tempfile.TemporaryDirectory() as t:
            t = pathlib.Path(t)
            L.unpack(self.archive(t, ('bin/a', b'x'), ('bin/b', tarfile.SYMTYPE, 'a')), t / 'one' / 'good')
            self.assertEqual((t / 'one/good/bin/a').read_bytes(), b'x')
            for n, member in enumerate((('../out', b'x'), ('a/../../out', b'x'), ('b', tarfile.SYMTYPE, '../../out'), ('b', tarfile.SYMTYPE, '/etc/passwd'), ('b', tarfile.LNKTYPE, '../out'), ('b', tarfile.FIFOTYPE, ''), ('b', tarfile.CHRTYPE, ''))):
                with self.assertRaises(L.Stop, msg=member): L.unpack(self.archive(t, member), t / str(n) / 'bad')
            L.unpack(self.archive(t, ('/out', b'x')), t / 'two' / 'inside')
            self.assertEqual([str(x.relative_to(t)) for x in t.rglob('out')], ['two/inside/out'])
            with self.assertRaisesRegex(L.Stop, 'too much'): L.unpack(self.archive(t, ('a', b'x' * 9), ('b', b'x' * 9)), t / 'three' / 'large', 10)

    def test_a_package_with_an_archive_over_the_limit_is_stopped(self):
        doc = document(RIGHT, '1.0', entry('a', 'SHA-256')); doc['metadata']['properties'] = [{'name': 'qnsqy-cbom:scan.limitReached', 'value': 'archive-bytes'}]
        source = facts_of(RIGHT, '1.0'); package = {**{k: v for k, v in source.items() if k != 'commit'}, 'package': 'a.tar.gz', 'sha256': 'a' * 64}
        L.look(json.dumps(doc), 'Right', '1.0', source, TOOL)
        with self.assertRaisesRegex(L.Stop, 'an archive in it is larger'): L.look(json.dumps(doc), 'Right', '1.0', package, TOOL)

    def test_the_page_of_a_package(self):
        facts = {**{k: v for k, v in facts_of(RIGHT, '1.0').items() if k != 'commit'}, 'package': 'a-1.0.tar.gz', 'sha256': 'a' * 64}
        def shown(facts, where): L.look_facts(RIGHT, facts, '1.0'); return L.page(RIGHT, facts, {'right': document(RIGHT, '1.0', entry('a', 'SHA-256', where, line=None))})
        self.assertIn('\n| SHA-256 | `bin/a` |\n', shown(facts, 'a-1.0.tar.gz!/a-1.0.tar!/bin/a'))
        text = shown({**facts, 'unpack': True}, 'bin/a')
        self.assertIn('/releases/download/v1.0/a-1.0.tar.gz\nmkdir right\ntar -xf a-1.0.tar.gz -C right\nnpx qnsqy-cbom scan right --target-name Right ', text)
        self.assertIn('\n| SHA-256 | `bin/a` |\n', text)

    def test_a_go_program_names_all_of_its_modules_itself(self):
        def go(where): return {'type': 'library', 'bom-ref': 'go', 'name': 'Go standard library 1.27.3', 'version': '1.27.3', 'evidence': {'occurrences': [{'location': where}]}}
        program = {**{k: v for k, v in facts_of(RIGHT, '1.0').items() if k != 'commit'}, 'package': 'right-linux', 'sha256': 'a' * 64}; row = {**RIGHT, 'what': 'the released program'}
        def told(facts, *entries): text = L.page(row, facts, {'right': document(RIGHT, '1.0', *entries)}); return text, 'Of the modules in a Go program, this list names only libraries of cryptography, with a release of their own and one main version of each. The program itself names all of its modules: `go version -m FILE`.\n\n' in text
        text, said = told(program, go('right-linux')); self.assertTrue(said)
        self.assertIn('\nThe cryptography in the released program `right-linux` of [Right](https://github.com/some/right) (SHA-256 `', text)
        self.assertIn(' libraries included. Right may use only a part of it.\n', text)
        self.assertFalse(told(program, entry('a', 'SHA-256', 'right-linux', line=None))[1])
        text, said = told(facts_of(RIGHT, '1.0'), go('go.mod')); self.assertFalse(said); self.assertIn(' file. The tables below name everything in it.\n', text)
        # The same for a program in an image, when no later layer has replaced it.
        image, there = {**facts_of(RIGHT, '1.0'), 'images': [{'key': 'right', 'name': 'Right', 'version': '1.0', 'image': 'example.com/right/right:1.0', 'sha256': 'a' * 64, 'date': '2026-12-29'}]}, go('usr/bin/x')
        for words, wanted in ('is built in, by the text "go1.27.3" (ELF, x86-64, 64 bits)', True), ('is built in, by the text "go1.27.3" (ELF, x86-64, 64 bits), replaced by layer 9 of image 1', False):
            there['evidence']['occurrences'][0]['additionalContext'] = words; self.assertEqual(told(image, there)[1], wanted)

    def test_programs_that_name_no_function_are_told(self):
        facts = {**{k: v for k, v in facts_of(RIGHT, '1.0').items() if k != 'commit'}, 'package': 'a.rpm', 'sha256': 'a' * 64}
        doc = document(RIGHT, '1.0', entry('a', 'SHA-256', 'a.rpm!/a')); self.assertNotIn('name none', L.page(RIGHT, facts, {'right': doc}))
        doc['metadata']['properties'] = [{'name': 'qnsqy-cbom:scan.notUnderstoodPath', 'value': f'{x}: holds cryptography that was built in without the names of its functions: only fixed tables tell that it is there'} for x in 'ab']
        self.assertIn('cryptographic functions: 2. ', L.page(RIGHT, facts, {'right': doc}))


class Private(unittest.TestCase):
    def test_private_things_are_taken_out(self):
        doc = document(RIGHT, '1.0', entry('pub', 'RSA-2048 public key', 'a.pem', 'related-crypto-material'), entry('priv', 'RSA-2048 private key', 'b.pem', 'related-crypto-material'),
                       entry('hash', 'bcrypt password hash', 'c.txt', 'related-crypto-material'), entry('beside', 'RSA-2048', 'b.pem'), entry('off', 'Certificate check switched off', 'd.go', 'protocol'), entry('rsa', 'RSA', 'e.go'))
        doc['components'][5]['cryptoProperties']['relatedCryptographicAssets'] = [{'type': 'privateKey', 'ref': 'priv'}, {'type': 'publicKey', 'ref': 'pub'}]
        doc['components'][5]['properties'] = [{'name': 'qnsqy-cbom:finding', 'value': 'old'}]
        doc['dependencies'] = [{'ref': 'rsa', 'dependsOn': ['priv', 'pub']}, {'ref': 'priv'}]
        doc['vulnerabilities'] = [{'id': 'x'}]
        doc['metadata']['properties'] = [{'name': 'qnsqy-cbom:scan.partlyReadPath', 'value': 'b.pem'}, {'name': 'qnsqy-cbom:scan.partlyReadPath', 'value': 'long.txt'}]
        L.clean(doc)
        self.assertEqual([c['bom-ref'] for c in doc['components']], ['pub', 'rsa'])
        self.assertEqual(doc['components'][1]['cryptoProperties']['relatedCryptographicAssets'], [{'type': 'publicKey', 'ref': 'pub'}])
        self.assertEqual((doc['dependencies'], doc['metadata']['properties']), ([{'ref': 'rsa', 'dependsOn': ['pub']}], [{'name': 'qnsqy-cbom:scan.partlyReadPath', 'value': 'long.txt'}]))
        self.assertNotIn('vulnerabilities', doc); self.assertNotIn('b.pem', json.dumps(doc)); self.assertNotIn('finding', json.dumps(doc))
        L.look(json.dumps(doc), 'Right', '1.0', facts_of(RIGHT, '1.0'), TOOL)

    def test_a_list_names_and_does_not_judge(self):
        judging = [('finding', 'weak'), ('protocol.weakVersion', 'TLS 1.0'), ('quantum', 'vulnerable'), ('nist-ir-8547', 'deprecated after 2030'), ('nist-transition', 'disallowed after 2027'), ('fips', 'not-approved'), ('fips.basis', 'x'),
                   ('library.support', 'ended'), ('library.notMaintained', 'x'), ('tls.permits.weak', 'RC4'), ('tls.permits.null.oldSoftware', 'x'), ('tls.setting.notInEffect', 'line 3'), ('tls.cipherList.selectNothing', 'x'), ('database.tls', 'off: x'),
                   ('protocol.noEncryption', 'x'), ('ats.exception', 'x'), ('encryption', 'off'), ('encryption', 'none, the data is stored in the clear'), ('encryption', 'AES-CBC; none, the data is stored in the clear'), ('dnssec.validation', 'off'), ('dnssec.registry.useForSigning', 'MUST NOT')]
        naming = [('quantum', 'resistant'), ('quantum', 'post-quantum'), ('quantum', 'unknown'), ('library.fileNumber', '1'), ('tls.versions', 'TLS 1.0, TLS 1.2'), ('tls.setting.SSLHonorCipherOrder', 'on'), ('encryption', 'a key service, whose algorithm the file does not name'),
                  ('dnssec.validation', 'on'), ('key.state.reason', 'revoked, in OpenPGP'), ('ssh.KexAlgorithms.change', 'removed from the OpenSSH default list'), ('scan.codeNotRead.C shell', '5')]
        remarks = lambda those: [{'name': 'qnsqy-cbom:' + name, 'value': value} for name, value in those]
        doc = document(RIGHT, '1.0', entry('rsa', 'RSA', 'e.go', properties=remarks(judging + naming) + [{'name': 'cdx:other', 'value': 'x'}]), entry('jwt', 'JWT without a signature', 'f.go'))
        doc['components'][0]['evidence']['occurrences'][0]['additionalContext'] = 'public exponent: 3, which FIPS 186-5 does not allow for a new key'
        facts = facts_of(RIGHT, '1.0')
        for name, value in judging:
            one = document(RIGHT, '1.0', entry('rsa', 'RSA', 'e.go', properties=remarks([(name, value)])))
            with self.assertRaises(L.Stop, msg=name): L.look(json.dumps(one), 'Right', '1.0', facts, TOOL)
        with self.assertRaises(L.Stop): L.look(json.dumps(document(RIGHT, '1.0', entry('jwt', 'JWT without a signature'))), 'Right', '1.0', facts, TOOL)
        L.clean(doc)
        self.assertEqual([c['bom-ref'] for c in doc['components']], ['rsa'])
        self.assertEqual(doc['components'][0]['properties'], remarks(naming) + [{'name': 'cdx:other', 'value': 'x'}])
        self.assertEqual(doc['components'][0]['evidence']['occurrences'][0]['additionalContext'], 'public exponent: 3')
        L.look(json.dumps(doc), 'Right', '1.0', facts, TOOL)

    def test_a_remark_that_nobody_has_sorted_stays_out_and_is_named(self):
        doc = document(RIGHT, '1.0', entry('rsa', 'RSA', 'e.go', properties=[{'name': 'qnsqy-cbom:brandNew', 'value': 'x'}]))
        L.NOT_SORTED.clear(); L.clean(doc)
        self.assertNotIn('properties', doc['components'][0]); self.assertEqual(dict(L.NOT_SORTED), {'brandNew': 1}); L.NOT_SORTED.clear()

    def test_what_names_an_entry_that_is_left_out(self):
        public = entry('pub', 'EC-P-224 public key', 'a_test.go', 'related-crypto-material', line=9)
        public['cryptoProperties']['relatedCryptoMaterialProperties'] = {'algorithmRef': 'curve', 'relatedCryptographicAssets': [{'type': 'algorithm', 'ref': 'curve'}]}
        certificate = entry('cert', 'CN=x', 'x.pem', 'certificate')
        certificate['cryptoProperties']['certificateProperties'] = {'subjectPublicKeyRef': 'other', 'subjectName': 'CN=x'}
        suites = entry('tls', 'TLS', 'n.conf', 'protocol', properties=[{'name': 'x', 'value': 'priv'}, {'name': 'y', 'value': 'z'}])
        suites['cryptoProperties']['protocolProperties'] = {'cipherSuites': [{'name': 'A', 'algorithms': ['priv', 'curve']}, {'name': 'B', 'algorithms': ['priv']}]}
        doc = document(RIGHT, '1.0', entry('priv', 'EC-P-224 private key', 'a_test.go', 'related-crypto-material'), entry('curve', 'EC-P-224', 'a_test.go'), entry('alone', 'EC-P-521', 'a_test.go'),
                       entry('other', 'RSA public key', 'a_test.go', 'related-crypto-material'), public, certificate, suites)
        L.clean(doc)
        left = {c['bom-ref']: c for c in doc['components']}
        self.assertEqual(list(left), ['curve', 'pub', 'cert', 'tls'])
        self.assertEqual(L.spots(left['curve']), []); self.assertEqual(left['pub']['cryptoProperties']['relatedCryptoMaterialProperties']['algorithmRef'], 'curve')
        self.assertEqual(left['cert']['cryptoProperties']['certificateProperties'], {'subjectName': 'CN=x'})
        self.assertEqual(left['tls']['cryptoProperties']['protocolProperties'], {'cipherSuites': [{'name': 'A', 'algorithms': ['curve']}, {'name': 'B'}]})
        self.assertEqual(left['tls']['properties'], [{'name': 'y', 'value': 'z'}])

    def test_the_file_of_a_secret_key_is_not_told_by_another_entry(self):
        for name in ('Kerberos keys (aes256-cts-hmac-sha1-96): user.keytab', 'TSIG key', '2048-bit secret key'):
            doc = document(RIGHT, '1.0', entry('key', name, 'user.keytab', 'related-crypto-material', line=None), entry('beside', 'AES-256-CTS', 'user.keytab', line=None), entry('rsa', 'RSA', 'e.go'))
            L.clean(doc)
            self.assertEqual([c['bom-ref'] for c in doc['components']], ['rsa'], name)

    # The name of a certificate, and what a public list says in its place.
    ADDRESSES = {'C=HU, CN=Root CA 2009, Email=info@example.com': 'C=HU, CN=Root CA 2009, Email=(left out)', 'CN=x, Email=joe+work@example.com, C=US': 'CN=x, Email=(left out), C=US', 'EMAILADDRESS=JOE@EXAMPLE.COM, CN=x': 'EMAILADDRESS=(left out), CN=x',
                 'CN=x/emailAddress=joe@example.com': 'CN=x/emailAddress=(left out)', 'E=joe@example.com': 'E=(left out)', 'MAIL=joe@example.com, CN=x': 'MAIL=(left out), CN=x', '1.2.840.113549.1.9.1=#16036a6f65, CN=x': '1.2.840.113549.1.9.1=(left out), CN=x',
                 'CN=x, Email=a@example.com, Email=b@example.com': 'CN=x, Email=(left out), Email=(left out)', 'CN=joe+work@example.com, O=x': 'CN=(left out), O=x', 'CN=JOE.SMITH@EXAMPLE.COM': 'CN=(left out)', 'CN=joe@m\u00fcller.example': 'CN=(left out)', 'CN=j\u00f6e@xn--mller-kva.example': 'CN=(left out)',
                 'CN=x, Email=joe.smi\u2026': 'CN=x, Email=(left out)', 'CN=x, E=joe.s': 'CN=x, E=(left out)', 'CN=x, emailAddress=joe.s': 'CN=x, emailAddress=(left out)', 'CN=x, MAIL=joe.s': 'CN=x, MAIL=(left out)', 'CN=joe@openssh.com': 'CN=(left out)', 'CN=joe@exam\u2026': 'CN=(left out)', 'CN=joe@': 'CN=(left out)', 'CN=Joe Smith <joe@example.com>, O=x': 'CN=Joe Smith <(left out)>, O=x', 'CN=joe%40example.com': 'CN=(left out)', 'CN=joe\uff20example.com': 'CN=(left out)',
                 'O=mkcert development CA, OU=joe@laptop (Joe Smith), CN=mkcert joe@laptop (Joe Smith)': 'O=mkcert development CA, OU=(left out), CN=mkcert (left out)', 'CN=server joe@example.com': 'CN=server (left out)',
                 'DNS:a.example, URI:mailto:joe@example.com, email:joe@example.com, email:b.smi': 'DNS:a.example, URI:mailto:(left out), email:(left out), email:(left out)'}
    NO_ADDRESSES = ['C=US, O=A + B, Inc., CN=Email and more, E=', 'CN=localhost@1496330654', 'CN=127.0.0.1-ca@1721199115, O=x', 'URI:https://github.com/o/r/.github/workflows/release.yml@refs/heads/main', 'URI:https://github.com/o/r/.github/workflows/a.yml@' + 'a1' * 20, 'CN=x, Email=(left out)', '@cert-authority']

    PEOPLE = {'CN=x, surname=Smith, givenName=Joe, O=y': 'CN=x, surname=(left out), givenName=(left out), O=y', 'CN=Joe Smith, SN=Smith, GN=Joe': 'CN=(left out) (left out), SN=(left out), GN=(left out)', 'C=US/SN=Smith/GN=Joe/CN=x': 'C=US/SN=(left out)/GN=(left out)/CN=x',
              'CN=JOE VAN DER BERG, SURNAME=van der Berg+GIVENNAME=Joe': 'CN=(left out) (left out), SURNAME=(left out)+GIVENNAME=(left out)', '2.5.4.4=#13054a6f65, OID.2.5.4.42=Joe, CN=x': '2.5.4.4=(left out), OID.2.5.4.42=(left out), CN=x', 'surname=Smith, Jr., CN=x': 'surname=(left out), CN=x',
              'CN=Smithson & Smith\u2026, SN=Smith': 'CN=Smithson & (left out)\u2026, SN=(left out)', 'SN=Out, CN=Left Out, Email=joe@example.com': 'SN=(left out), CN=Left (left out), Email=(left out)', 'CN=x, SN=joe@example.com': 'CN=x, SN=(left out)', 'SN=Joe joe@example.com': 'SN=(left out)', 'CN=Ho Chi, SN=Ho, GN=Ho Chi': 'CN=(left out), SN=(left out), GN=(left out)',
              ', '.join(f'SN=a{n}' for n in range(10)) + ', CN=a1': 'SN=(left out), ' * 10 + 'CN=a1'}
    NO_PEOPLE = ['serialNumber=12, CN=x', 'CN=SN, O=GN, name=moby, uid=joe', '2.5.4.41=x, 2.5.4.5=y, 12.5.4.4=z', 'CN=x, SN=(left out)', 'CN=surname, GN=']

    def test_mail_addresses_and_names_of_people_are_left_out(self):
        for name, wanted in {**self.ADDRESSES, **self.PEOPLE}.items():
            self.assertEqual(L.without_address(name), wanted); self.assertEqual(L.without_address(wanted), wanted)
        for name in self.NO_ADDRESSES + self.NO_PEOPLE: self.assertEqual(L.without_address(name), name)

    def certificate(self, ref, name, **more):
        made = entry(ref, name, 'certs/joe@example.com.pem', 'certificate', **more)
        made['cryptoProperties']['certificateProperties'] = {'subjectName': name, 'issuerName': name, 'subjectPublicKeyRef': 'key/' + ref, 'certificateExtensions': [{'commonExtensionName': 'subjectAlternativeName', 'commonExtensionValue': 'email:joe@example.com, DNS:a.example'}]}
        return made

    def test_an_address_is_left_out_wherever_it_stands_and_nothing_else(self):
        ssh = entry('key/1', 'RSA-2048 public key', 'alpine-devel@lists.example.org-1.rsa.pub', 'related-crypto-material', properties=[{'name': 'x', 'value': 'ssh-rsa-cert-v01@openssh.com'}])
        ssh['evidence']['occurrences'][0]['additionalContext'] = 'SSH public key (ssh-rsa-cert-v01@openssh.com) of joe@laptop'
        suites = 'chacha20-poly1305@openssh.com,hmac-sha2-256-etm@openssh.com,DEFAULT:@SECLEVEL=0'
        doc = document(RIGHT, '1.0', self.certificate('cert/a/joe@example.com', 'CN=x, Email=joe@example.com', description='of joe@example.com'), self.certificate('cert/a/ann@example.com', 'CN=x, Email=ann@example.com'), ssh, entry('key/2', 'RSA-2048 public key', kind='related-crypto-material'),
                       entry('s', 'SSH settings', kind='protocol', properties=[{'name': 'qnsqy-cbom:ssh.Ciphers', 'value': suites}, {'name': 'y', 'value': 'asks joe@example.com, not zoe.joe@example.com'}]),
                       {'type': 'library', 'bom-ref': 'lib/@noble/hashes@1.4.0', 'name': '@noble/hashes 1.4.0 (npm)', 'version': '1.4.0', 'purl': 'pkg:npm/%40noble/hashes@1.4.0'})
        doc['dependencies'] = [{'ref': 'cert/a/joe@example.com', 'dependsOn': ['key/1']}, {'ref': 'cert/a/ann@example.com', 'dependsOn': ['key/2', 'cert/a/joe@example.com']}]
        doc['metadata']['properties'] = [{'name': 'qnsqy-cbom:scan.partlyReadPath', 'value': 'certs/joe@example.com: why'}, {'name': 'other', 'value': 'joe@example.com'}]
        before = copy.deepcopy(doc); made = L.clean(doc); a, b, key, _, settings, library = made['components']
        for c in (a, b):
            self.assertEqual((c['name'], c['cryptoProperties']['certificateProperties']['subjectName'], c['cryptoProperties']['certificateProperties']['issuerName']), ('CN=x, Email=(left out)',) * 3)
            self.assertEqual(c['cryptoProperties']['certificateProperties']['certificateExtensions'][0]['commonExtensionValue'], 'email:(left out), DNS:a.example')
            self.assertEqual(c['evidence']['occurrences'][0]['location'], 'certs/joe@example.com.pem')
        # Two certificates that differ only in the address stay two, and what leads to one of them still does.
        self.assertEqual((a['bom-ref'], b['bom-ref'], a['description']), ('cert/a/(left out)-2', 'cert/a/(left out)', 'of (left out)'))
        self.assertEqual(made['dependencies'], [{'ref': 'cert/a/(left out)-2', 'dependsOn': ['key/1']}, {'ref': 'cert/a/(left out)', 'dependsOn': ['key/2', 'cert/a/(left out)-2']}])
        self.assertEqual(key['evidence']['occurrences'][0], {'location': 'alpine-devel@lists.example.org-1.rsa.pub', 'line': 1, 'additionalContext': 'SSH public key (ssh-rsa-cert-v01@openssh.com) of (left out)'})
        self.assertEqual((key['properties'], library, settings['properties'][0]), (before['components'][2]['properties'], before['components'][5], before['components'][4]['properties'][0]))
        self.assertEqual(settings['properties'][1]['value'], 'asks (left out), not zoe.joe@example.com')
        self.assertEqual([q['value'] for q in made['metadata']['properties']], ['certs/joe@example.com: why', '(left out)'])
        L.look(json.dumps(made), 'Right', '1.0', facts_of(RIGHT, '1.0'), TOOL)

    def test_a_list_with_a_mail_address_or_the_name_of_a_person_is_stopped(self):
        facts = facts_of(RIGHT, '1.0')
        def stopped(c):
            with self.assertRaisesRegex(L.Stop, 'a mail address or the name of a person is left', msg=c['name']): L.look(json.dumps(document(RIGHT, '1.0', c)), 'Right', '1.0', facts, TOOL)
        for name in [*self.ADDRESSES, *self.PEOPLE]:
            stopped(entry('a', name, kind='certificate'))
            if 'openssh.com' not in name: stopped(entry('a', name + ' public key', kind='related-crypto-material'))
        for place in ('subjectName', 'issuerName'): c = entry('a', 'CN=x', kind='certificate'); c['cryptoProperties']['certificateProperties'] = {place: 'CN=joe@example.com'}; stopped(c)
        for name in self.NO_ADDRESSES + self.NO_PEOPLE: L.look(json.dumps(document(RIGHT, '1.0', entry('a', name, 'joe@example.com.pem', 'certificate'))), 'Right', '1.0', facts, TOOL)
        L.look(json.dumps(document(RIGHT, '1.0', entry('a', 'hmac-sha2-256-etm@openssh.com'), entry('b', 'ssh-rsa-cert-v01@openssh.com public key', kind='related-crypto-material'))), 'Right', '1.0', facts, TOOL)

    def test_a_long_name_takes_no_long_time(self):
        for name in ('a' * 300_000, 'Email=' + ' ' * 300_000, '@' * 300_000, 'a@b ' + 'a' * 300_000, 'a@' + '1' * 300_000 + 'x', 'E=' + ',a' * 150_000 + '=', 'a@b (' * 60_000, '"' * 300_000, 'SN=' + ' ' * 300_000, 'SN=a, ' * 60_000, ', '.join(f'SN=a{n}' for n in range(40_000))):
            start = time.monotonic(); L.without_address(name); self.assertLess(time.monotonic() - start, 5, name[:9])

    def test_a_list_with_something_private_is_stopped(self):
        good, facts = document(RIGHT, '1.0', entry('a', 'SHA-256')), facts_of(RIGHT, '1.0')
        L.look(json.dumps(good), 'Right', '1.0', facts, TOOL)
        for name, kind in (('RSA-2048 private key', 'related-crypto-material'), ('sha512crypt password hash', 'related-crypto-material'), ('a.p12 keystore', 'related-crypto-material'), ('SIGNATURE', 'related-crypto-material'),
                           ('Certificate check switched off', 'protocol'), ('Unknown (the private key in it is not read)', 'algorithm'), (PRIVATE, 'algorithm'), ('$2b' + '$10$abc', 'algorithm'), ('$6' + '$abc', 'algorithm')):
            doc = copy.deepcopy(good); doc['components'].append(entry('b', name, kind=kind))
            with self.assertRaises(L.Stop, msg=name): L.look(json.dumps(doc), 'Right', '1.0', facts, TOOL)
        for change in ({'vulnerabilities': []}, {'components': []}, {'bomFormat': 'x'}, {'properties': [{'name': 'qnsqy-cbom:finding', 'value': 'x'}]}):
            with self.assertRaises(L.Stop, msg=change): L.look(json.dumps({**good, **change}), 'Right', '1.0', facts, TOOL)
        for name, version in (('Wrong', '1.0'), ('Right', '1.1')):
            with self.assertRaises(L.Stop): L.look(json.dumps(good), name, version, facts, TOOL)
        with self.assertRaises(L.Stop): L.look(json.dumps(document(RIGHT, '1.0', entry('a', 'SHA-256'), tool={**TOOL, 'program': 'b' * 64})), 'Right', '1.0', facts, TOOL)

    def test_facts_have_their_form(self):
        L.look_facts(RIGHT, facts_of(RIGHT, '1.0'), '1.0')
        for change in ({'version': '1.0|x'}, {'repo': 'a/b/c'}, {'repo': 'a/b](x'}, {'tag': 'v1.0;id'}, {'commit': 'main'}, {'date': 'soon'}, {'made': '<b>'}, {'tool': '`x`'}, {'folder': '../x'}, {'folder': '/x'},
                       {'package': 'a b'}, {'sha256': 'a' * 64}, {'more': 1}, {'tests': {'a.rs': [['1', 2]]}}, {'branch': 'main'}, {'images': []}):
            with self.assertRaises((L.Stop, ValueError, TypeError), msg=change): L.look_facts(RIGHT, {**facts_of(RIGHT, '1.0'), **change}, '1.0')
        with self.assertRaises(L.Stop): L.look_facts(RIGHT, facts_of(RIGHT, '1.0'), '1.1')

    def test_a_key_has_its_form_and_stands_there_once(self):
        with tempfile.TemporaryDirectory() as t, changed(HERE=pathlib.Path(t)):
            for keys, right in ((['right'], True), (['right', 'wrong'], True), (['right', 'right'], False), (['../x'], False), (['a/b'], False), (['Right'], False), ([''], False)):
                (L.HERE / 'projects.json').write_text(json.dumps({'tool': TOOL, 'projects': [{**RIGHT, 'key': key} for key in keys]}), encoding='utf-8')
                if right: L.load()
                else:
                    with self.assertRaises(L.Stop, msg=keys): L.load()

    def test_a_row_says_in_plain_words_what_a_page_leaves_out(self):
        with tempfile.TemporaryDirectory() as t, changed(HERE=pathlib.Path(t)):
            def loaded(**more): (L.HERE / 'projects.json').write_text(json.dumps({'tool': TOOL, 'projects': [{**RIGHT, **more}]}), encoding='utf-8'); return L.load()
            for more in ({'without': {'tests': '^t/', '`ci/a.b`': '^ci/', 'the keys of the makers (`KEYS`)': '^KEYS$'}}, {'keep': '^scripts/'}): loaded(**more)
            for more in ({'tests': '^t/'}, {'without': {'tests': '('}}, {'without': {'tests': ''}}, {'without': {'tests': 'x*'}}, {'without': {}}, {'without': '^t/'}, {'without': {'': '^t/'}}, {'without': {'a|b': '^t/'}}, {'without': {'<b>': '^t/'}}, {'without': {'`ci`.': '^ci/', '[x](y)': 'x'}},
                         {'without': {'a' * 80: 'x'}}, {'keep': '('}, {'keep': ''}, {'keep': ['x']}):
                with self.assertRaises(L.Stop, msg=more): loaded(**more)

    def test_a_link_instead_of_a_file_is_not_read(self):
        with tempfile.TemporaryDirectory() as t:
            f = pathlib.Path(t) / 'list'; f.symlink_to('/etc/hostname')
            with self.assertRaises(L.Stop): L.read(f)


class Pages(unittest.TestCase):
    def shown(self, facts, *entries):
        doc = document(RIGHT, '1.0', *entries)
        L.look_facts(RIGHT, facts, '1.0')
        return L.page(RIGHT, facts, {'right': doc})

    def test_hostile_names_stay_inside_their_cell(self):
        for name in HOSTILE:
            for text in (self.shown(facts_of(RIGHT, '1.0'), entry('a', name, name)),
                         self.shown({**{k: v for k, v in facts_of(RIGHT, '1.0').items() if k != 'commit'}, 'package': 'a.rpm', 'sha256': 'a' * 64}, entry('a', name, 'a.rpm!/' + name))):
                rows = [r for r in text.split('\n') if r.startswith('|')]
                self.assertEqual([len(re.findall(r'(?<!\\)\|', r)) for r in rows], [3, 3, 3], name)
                self.assertEqual(text.count('\n'), self.shown(facts_of(RIGHT, '1.0'), entry('a', 'x', 'x')).count('\n'), name)
                cells = re.sub(r'`[^`]*`', '', rows[2])
                links = re.findall(r'\]\(([^)]*)\)', cells)
                for link in links: self.assertTrue(link.startswith('https://github.com/some/right/blob/' + 'a' * 40 + '/') and not re.search(r'[\s<>"|`]', link), link)
                outside = re.sub(r'\]\([^)]*\)', ']', cells)
                self.assertNotRegex(outside, r'[<>`\\$*~]|!\[|://|www\.|\u202e', name)

    def test_a_path_that_leaves_the_project_is_no_link(self):
        for path in ('../x.go', '/etc/x', 'a/../../x', './x'):
            text = self.shown(facts_of(RIGHT, '1.0'), entry('a', 'SHA-256', path))
            self.assertNotIn('/blob/', text, path)

    # Code of the program, although a word in the name of the file sounds like a test, an example or a document.
    SHOWN = ['src/ssl_sample.c', 'shared/peerauth/proof.go', 'app/lib/activitypub/object_integrity_proof.rb', 'src/lib/server/signed-proof.ts', 'synapse/_scripts/hash_password.py', 'src/services/conda_scripts.rs',
             'pkg/router/view_docs.go', 'web/api/docs.ts', 'src/platform/windows_delete_test_cert.cc', 'utils/license-public-key-test.txt', 'misc/postgresql.conf.sample', 'proof/a.go', 'formal/a.go', 'crypto/fips/self_test.c',
             'crypto/self-tests/kat.c', 'src/attest.go', 'latest/a.go', 'src/Attests.go', 'lib/testimony.py', 'src/testnet.rs', 'api/openapi.spec.json', 'hack/update-openapi-spec.sh', 'src/LATEST.java', 'src/benchmark.go', 'scripts.py', 'src/docs.rs', 'github/a.go']
    ASIDE = {'tests': ['a_test.go', 'src/a_tests.rs', 'src/tests.rs', 'a.test.ts', 'a.test.tsx', 'a.spec.ts', 'test_a.py', 'test.sh', 'src/ATest.java', 'src/ATests.cs', 'conftest.py', 'lib/testing.go', 'deploy/.env.test', 'test/a.c', 'Tests/a.c', 'x/testdata/a.pem',
                       'reg-tests/a.vtc', 'src/__tests__/a.ts', 'unit_tests/a.c', 'a-tests.jar!/b.class', 'spec/a.rb', 'e2e/a.ts', 'x/fixtures/a.pem', 'pkg/_mock/a.go', 'fuzz/a.c', 'testsuite/a.c', 'internal/testutil/a.go', 'examples/a_test.go'],
             'benchmarks': ['lib/benches/a.rs'], 'examples': ['examples/a.go', 'sample-app/a.go', 'sample_apps/a.lock', 'example.yaml', 'deploy/.env.example'],
             'documentation': ['docs/a.yaml', 'doc/a.conf', 'Documentation/a.txt', 'README.md', 'x/README.md!/embedded-der-1', 'a.rst', 'a.mdx'], '`scripts`': ['scripts/a.sh', 'x/scripts/a.py'], '`.github`': ['.github/workflows/test.yml', 'x/.github/a.yml']}

    def test_a_word_in_the_name_of_a_file_does_not_make_it_a_test(self):
        why = L.Places(RIGHT, facts_of(RIGHT, '1.0')).why
        for path in self.SHOWN: self.assertIsNone(why({'location': path}), path)
        for words, paths in self.ASIDE.items():
            for path in paths: self.assertEqual(why({'location': path}), words, path)

    def test_code_of_the_projects_is_shown_and_their_tests_are_not(self):
        rows = {p['key']: p for p in L.load()['projects']}
        def why(key, path): return L.Places(rows[key], facts_of(RIGHT, '1.0')).why({'location': path})
        for key, path in (('haproxy', 'src/ssl_sample.c'), ('netbird', 'shared/management/certposture/proof.go'), ('netbird', 'shared/peerauth/proof.go'), ('zitadel', 'apps/login/src/lib/server/signed-proof.ts'), ('mastodon', 'app/lib/activitypub/object_integrity_proof.rb'),
                          ('synapse', 'synapse/_scripts/hash_password.py'), ('synapse', 'synapse/_scripts/register_new_matrix_user.py'), ('dify', 'api/services/external_agents/test_service.py'), ('harbor', 'make/photon/prepare/scripts/gencert.sh'),
                          ('jitsi-meet', 'doc/debian/jitsi-meet/jitsi-meet.example'), ('teleport', 'examples/chart/event-handler/templates/certificate.yaml'), ('cloudstack', 'scripts/util/keystore-setup'), ('zulip', 'scripts/setup/generate_secrets.py'), ('wazuh', 'api/scripts/wazuh_manager_apid.py')):
            self.assertIsNone(why(key, path), path)
        for key, path, words in (('teleport', 'lib/auth/testauthority/testauthority.go', 'tests'), ('kong', 't/01-pdk/a.t', 'tests'), ('spire', 'conf/agent/dummy_root_ca.crt', 'examples'), ('zitadel', 'benchmark/Makefile', 'benchmarks'), ('ray', 'ci/env/test/install.sh', '`ci`')): self.assertEqual(why(key, path), words, path)

    def test_a_project_can_leave_out_more_and_keep_what_is_its_code(self):
        p = {**RIGHT, 'without': {'tests': '^t/', '`ci`': '^ci/', 'the website': '^www/'}, 'keep': '^(api/scripts|t/real)/'}
        why = L.Places(p, facts_of(RIGHT, '1.0', tests={'api/scripts/a.rs': [[1, 5]]})).why
        self.assertEqual([why({'location': x, 'line': 9}) for x in ('t/a.t', 'tests/a.c', 'ci/test/a.sh', 'www/docs/a.yaml', 'scripts/a.sh', 'api/scripts/a.rs', 't/real/a.c', 'src/a.c')], ['tests', 'tests', '`ci`', 'the website', '`scripts`', None, None, None])
        # A test inside of a file of the program stays one.
        self.assertEqual(why({'location': 'api/scripts/a.rs', 'line': 3}), 'tests')

    def told(self, facts, *entries, **more):
        """What the page says about its own tables, behind the name of the file."""
        text = L.page({**RIGHT, **more}, facts, {'right': document(RIGHT, '1.0', *entries)})
        return re.search(r'^\*\*\[right\.cbom\.json\].* is the list as a CycloneDX 1\.7 file\. (.*)$', text, re.M)[1]

    def test_the_commands_fetch_what_the_list_was_made_from(self):
        def commands(facts): return re.search(r'^Make it yourself:\n\n```\n(.*?)\n```$', L.page(RIGHT, facts, {'right': document(RIGHT, facts['version'], entry('a', 'RSA'))}), re.M | re.S)[1].split('\n')
        tag, scan = facts_of(RIGHT, '1.0'), 'npx qnsqy-cbom scan {} --target-name Right --target-version {} --output right.cbom.json'
        self.assertEqual(commands(tag), ['git clone --depth 1 --branch v1.0 https://github.com/some/right', scan.format('right', '1.0')])
        # A branch has another commit tomorrow, and the version in the command names the one of the list.
        branch = {k: v for k, v in tag.items() if k != 'tag'} | {'branch': 'main', 'version': 'main-aaaaaaa'}
        there = ['git init right', 'git -C right fetch --depth 1 https://github.com/some/right ' + 'a' * 40, 'git -C right checkout FETCH_HEAD']
        self.assertEqual(commands(branch), [*there, scan.format('right', 'main-aaaaaaa')])
        # npx stops in the folder of a project that asks for pnpm. So no command goes in there.
        self.assertEqual(commands({**branch, 'folder': 'backend'}), [*there, scan.format('right/backend', 'main-aaaaaaa')])
        # And so it stands on every page of the library.
        for p in L.load()['projects']:
            for folder, facts in L.lists(p['key']):
                if 'commit' not in facts: continue
                text = (folder / 'README.md').read_text(encoding='utf-8')
                self.assertIn(f"\ngit clone --depth 1 --branch {facts['tag']} {L.address(facts['repo'])}\n" if 'tag' in facts else f" fetch --depth 1 {L.address(facts['repo'])} {facts['commit']}\n", text, folder)
                self.assertNotIn('\ncd ', text, folder)

    def test_a_page_says_what_its_tables_leave_out(self):
        facts, code, test = facts_of(RIGHT, '1.0'), entry('a', 'SHA-256'), entry('b', 'DES', 'a_test.go')
        self.assertEqual(self.told(facts, code), 'The tables below name everything in it.')
        self.assertEqual(self.told(facts, code, test), 'The tables below leave out tests. The file has these places, too.')
        self.assertEqual(self.told(facts_of(RIGHT, '1.0', tests={'a.go': [[1, 1]]}), code, entry('c', 'MD5', 'b.go')), 'The tables below leave out tests. The file has these places, too.')
        self.assertEqual(self.told(facts, code, entry('b', 'DES', 'scripts/a.sh')), 'The tables below leave out the folder `scripts`. The file has these places, too.')
        # Each word stands there only when the list has such a place, in a fixed order, and folders come last.
        every = [entry(path, 'DES', path) for path in ('ci/a.sh', 'www/a.html', 'docs/a.md', '.github/a.yml', 'examples/a.go', 'scripts/a.sh', 'benches/a.rs', 'a_test.go')]
        own = {'the website': '^www/', '`ci`': '^ci/', '`tools`': '^tools/'}
        self.assertEqual(self.told(facts, code, *every, without=own), 'The tables below leave out tests, benchmarks, examples, documentation, the website and the folders `scripts`, `.github` and `ci`. The file has these places, too.')
        self.assertEqual(self.told(facts, code, *every[:2], without=own), 'The tables below leave out the website and the folder `ci`. The file has these places, too.')
        # What the scan did not read is not in the file either.
        self.assertEqual(self.told({**facts, 'ignore': ['**/vendor/**', 'a/b.c']}, code, test), 'The tables below leave out tests. The file has these places, too. The scan did not read `vendor` and `a/b.c`.')
        package = {**{k: v for k, v in facts.items() if k != 'commit'}, 'package': 'a.rpm', 'sha256': 'a' * 64}
        self.assertEqual(self.told(package, entry('a', 'SHA-256', 'a.rpm!/a')), 'The tables below name everything that was found inside, libraries included. Right may use only a part of it.')
        self.assertEqual(self.told(package, entry('a', 'SHA-256', 'a.rpm!/a'), entry('b', 'DES', 'a.rpm!/usr/share/doc/a')), 'The tables below name what was found inside, libraries included. Right may use only a part of it. The tables leave out documentation. The file has these places, too.')

    def test_a_page_says_what_only_the_file_has(self):
        def key(ref, name='RSA-2048 public key', where='a.pem', sort='public-key'): return entry(ref, name, where, cryptoProperties={'assetType': 'related-crypto-material', 'relatedCryptoMaterialProperties': {'type': sort}})
        def person(ref, name, where='a.pem'): return entry(ref, name, where, cryptoProperties={'assetType': 'certificate', 'certificateProperties': {'notValidAfter': '2030-01-01T00:00:00Z'}})
        facts, code = facts_of(RIGHT, '1.0'), entry('a', 'SHA-256')
        self.assertEqual(self.told(facts, code, key('k')), 'The file also has 1 public key, which the tables below do not show.')
        unknown = [entry(f'u{n}', name, f'{n}.go') for n, name in enumerate(['Unknown (XSalsa20)', 'Unknown (KECCAK-256)', 'Unknown (XSalsa20)'])]
        few = [person('c', 'O=x, CN=Jane Doe'), person('d', 'CN=John Roe'), key('k'), key('l'), *unknown, entry('b', 'DES', 'a_test.go')]
        self.assertEqual(self.told(facts, code, *few), 'The tables below leave out tests. The file has these places too, and also 2 certificates, 2 public keys, `Unknown (KECCAK-256)` and `Unknown (XSalsa20)`, which the tables do not show.')
        text = L.page(RIGHT, facts, {'right': document(RIGHT, '1.0', code, *few)}); self.assertNotIn('Jane', text); self.assertNotIn('Roe', text)
        # Those that only stand in tests are tests, a call that is chosen at run time has a table of its own, and a name that no table can hold is told, too.
        call = entry('r', 'Unknown (chosen at run time)'); call['evidence']['occurrences'][0]['symbol'] = 'hash.New'
        self.assertEqual(self.told(facts, code, person('c', 'CN=x', 'test/a.pem'), key('k', where='test/a.pem'), call), 'The tables below leave out tests. The file has these places, too.')
        self.assertEqual(self.told(facts, code, entry('r', L.CHOSEN)), 'The file also has `Unknown (chosen at run time)`, which the tables below do not show.')
        self.assertEqual(self.told(facts, code, key('p', 'Placeholder for RSA PUBLIC KEY', sort='other')), 'The file also has `Placeholder for RSA PUBLIC KEY`, which the tables below do not show.')
        many = [entry(f'u{n}', f'Unknown (x{n})') for n in range(12)]
        self.assertIn('`Unknown (x7)` and 1 more name, which', self.told(facts, code, *many[:9]))
        self.assertEqual(self.told(facts, code, *many), 'The file also has ' + ', '.join(f'`Unknown (x{n})`' for n in range(8)) + ' and 4 more names, which the tables below do not show.')
        # A package has a table of certificates, and calls that are chosen at run time stand only in its file.
        package = {**{k: v for k, v in facts.items() if k != 'commit'}, 'package': 'a.rpm', 'sha256': 'a' * 64}
        self.assertEqual(self.told(package, entry('a', 'SHA-256', 'a.rpm!/a'), person('c', 'CN=x', 'a.rpm!/a.pem'), key('k', where='a.rpm!/a.pem'), {**call, 'evidence': {'occurrences': [{'location': 'a.rpm!/a', 'symbol': 'hash.New'}]}}),
                         'The tables below name what was found inside, libraries included. Right may use only a part of it. The file also has 1 public key and `Unknown (chosen at run time)`, which the tables do not show.')
        own = person('c', 'CN=x', 'a.rpm!/a.pem'); own['cryptoProperties']['certificateProperties']['relatedCryptographicAssets'] = [{'type': 'publicKey', 'ref': 'k'}]
        self.assertEqual(self.told(package, entry('a', 'SHA-256', 'a.rpm!/a'), own, key('k', where='a.rpm!/a.pem')), 'The tables below name everything that was found inside, libraries included. Right may use only a part of it.')
        # A program can hold cryptography without the names of its functions, and the page of a package counts those.
        doc = document(RIGHT, '1.0', entry('a', 'SHA-256', 'a.rpm!/a')); doc['metadata']['properties'] = [{'name': 'qnsqy-cbom:scan.notUnderstoodPath', 'value': words} for words in ('a.rpm!/a: only fixed tables tell that it is there', 'a.rpm!/b: only fixed tables tell that it is there', 'a.rpm!/c.conf:3: something else')]
        self.assertIn('\nPrograms in it that name none of their cryptographic functions: 2. Of these, the list has algorithms with fixed numbers of their own, such as SHA-256. The rest stands in the source.\n', L.page(RIGHT, package, {'right': doc}))
        self.assertNotIn('Programs in it', L.page(RIGHT, facts, {'right': doc}))
        for name in HOSTILE:
            said = self.told(facts, code, entry('u', f'Unknown ({name})')); self.assertRegex(said, r'^The file also has `[^`]*`, which the tables below do not show\.$', name)

    def test_tests_are_left_out(self):
        facts = facts_of(RIGHT, '1.0', tests={'a.rs': [[10, 20], [30, 40]]})
        text = self.shown(facts, *(entry(str(n), f'SHA-{n}', where, line=n) for n, where in ((1, 'a_test.go'), (2, 'tests/a.go'), (3, 'docs/a.md'), (5, 'a.rs'), (15, 'a.rs'), (25, 'a.rs'), (30, 'a.rs'), (41, 'a.rs'), (50, 'a.spec.ts!/embedded-der-1'), (51, 'a.ts!/embedded-der-1'))))
        self.assertEqual(re.findall(r'^\| (SHA-\d+) ', text, re.M), ['SHA-25', 'SHA-41', 'SHA-5', 'SHA-51'])

    def test_a_call_whose_algorithm_is_chosen_at_run_time_is_shown(self):
        def call(where, line, symbol): return {'location': where, 'line': line, **({'symbol': symbol} if symbol else {})}
        def of(*calls, name='Unknown (chosen at run time)'): c = entry(name, name); c['evidence']['occurrences'] = list(calls); return c
        facts = facts_of(RIGHT, '1.0', tests={'b.rs': [[5, 9]]})
        text = self.shown(facts, of(call('c.go', 3, 'cipher.NewCBCDecrypter'), name='Unknown (CBC, block cipher not known)'), of(call('b.java', 10, 'Mac.getInstance'), call('b.java', 9, 'MessageDigest.getInstance'), call('a10.go', 1, 'cipher.NewGCM'), call('a9.go', 1, 'cipher.NewGCM'),
                          call('src/test/java/x.java', 3, 'Cipher.getInstance'), call('b.rs', 7, 'new'), call('c.go', 4, None)))
        at = 'https://github.com/some/right/blob/' + 'a' * 40
        rows = [f'| `{symbol}` | [{where}:{line}]({at}/{where}#L{line}) |' for where, line, symbol in (('a9.go', 1, 'cipher.NewGCM'), ('a10.go', 1, 'cipher.NewGCM'), ('b.java', 9, 'MessageDigest.getInstance'), ('b.java', 10, 'Mac.getInstance'))]
        self.assertIn('\n## Chosen at run time\n\nThe list has the place of each of these calls. Most often the algorithm comes from a variable, a setting or a key. ', text)
        self.assertIn('\n\n| Call | Where |\n|---|---|\n' + '\n'.join(rows) + '\n\n', text)
        # In a package it would be the functions that a program could call, and a page without such a call has no empty table.
        package = {**{k: v for k, v in facts.items() if k != 'commit'}, 'package': 'a.rpm', 'sha256': 'a' * 64}
        for one, *entries in (package, of(call('a.rpm!/a', None, 'EVP_CIPHER_fetch'))), (facts, of(call('a_test.go', 1, 'cipher.NewGCM'))), (facts, entry('a', 'SHA-256')): self.assertNotIn('Chosen at run time', self.shown(one, *entries))
        for name in HOSTILE:
            row, = [r for r in self.shown(facts, of(call('a.go', 1, name))).split('\n') if r.endswith('#L1) |')]
            self.assertEqual(len(re.findall(r'(?<!\\)\|', row)), 3, name); self.assertNotRegex(re.sub(r'`[^`]*`|\]\([^)]*\)', '', row), r'[<>`\\$*~]|!\[|://|www\.|\u202e', name)

    def test_where_tests_stand_in_a_file(self):
        rust = ['use x;', '#[cfg(test)]', '#[allow(x)]', '// why', 'mod tests {', '    let a = r#"{', '}', '"#;', '}', '', 'fn real() {', '}', '#[cfg(test)]', 'use y;', '#[cfg(test)]', 'pub(crate) mod more {', '}', '']
        self.assertEqual(L.rust_tests(rust), [[2, 9], [15, 17]])
        for row, wanted in {'#[cfg(all(test, feature = "sqlite"))]': [[1, 3]], '#[cfg(all(unix, any(a, all(b, c)), test))] // why': [[1, 3]], '#[cfg(any(test, feature = "x"))]': [], '#[cfg(all(unix, not(test)))]': [], '#[cfg(all(unix, any(x, all(test, y))))]': [], '#[cfg(feature = "test")]': []}.items():
            self.assertEqual(L.rust_tests([row, 'mod tests {', '}', '']), wanted, row)
        erlang = ['-ifdef(TEST).', 'a.', '-endif.', '-ifdef(X).', '-ifdef(TEST).', '-ifdef(Y).', '-endif.', '-else.', 'b.', '-endif.', '-endif.', '-ifndef(TEST).', 'c.', '-endif.']
        self.assertEqual(L.erlang_tests(erlang), [[1, 3], [5, 8]])

    def test_two_packages_under_one_name_are_told_apart(self):
        def library(name, version=None): return {'type': 'library', 'bom-ref': name, 'name': name, **({'version': version} if version else {}), 'evidence': {'occurrences': [{'location': 'a.lock', 'line': 1}]}}
        text = self.shown(facts_of(RIGHT, '1.0'), library('blake3 1.8.5 (crates.io)', '1.8.5'), library('blake3 (PyPI, version not settled)'), library('X for Java 2.1 (Maven package org.x:a)', '2.1'), library('X for Java (Maven package org.x:b, version not settled)'),
                          library('ring 0.17 (crates.io, asked for)'), library('ring 0.17.14 (crates.io)', '0.17.14'), library('github.com/j/jwt v4.5.2', 'v4.5.2'), library('github.com/j/jwt v5.3.1', 'v5.3.1'))
        self.assertEqual(re.findall(r'^\| (\S.*?) \| (.*?) \| \[', text, re.M), [('blake3 (crates.io)', '1.8.5'), ('blake3 (PyPI)', 'not named there'), ('github.com/j/jwt', 'v4.5.2'), ('github.com/j/jwt', 'v5.3.1'),
                         ('ring', '0.17.14'), ('X for Java (org.x:a)', '2.1'), ('X for Java (org.x:b)', 'not named there')])
        text = self.shown(facts_of(RIGHT, '1.0'), library('github.com/a/b (Go module, another one stands in for it, version not settled)'))
        self.assertIn('| github.com/a/b | another module stands in for it | [a.lock:1]', text)

    def test_settings_say_where_they_are_set(self):
        def seen(where): return [{'name': 'qnsqy-cbom:seenIn', 'value': where}]
        text = self.shown(facts_of(RIGHT, '1.0'), entry('a', 'TLS settings: TLS settings, ca.json', 'ca.json', 'protocol', properties=seen('settings')), entry('b', 'TLS 1.2 settings: Go program, a.go', 'a.go', 'protocol', properties=seen('program-code')),
                          entry('c', 'TLS 1.3 settings: Go program, a.go', 'a.go', 'protocol', properties=seen('program-code')), entry('d', 'TLS settings: TLS settings, opts.go', 'opts.go', 'protocol', properties=seen('program-code')),
                          entry('e', 'SSH', 'a.go', 'protocol', line=7), entry('f', 'PostgreSQL connection', 'a.yaml', 'protocol', properties=seen('settings')))
        self.assertEqual(re.findall(r'^\| (\S.*?) \| (.*?) \| \[', text, re.M), [('PostgreSQL connection', 'settings file'), ('SSH', 'code'), ('TLS', 'code'), ('TLS', 'settings file'), ('TLS 1.2 and 1.3', 'Go program')])

    def test_a_second_row_of_a_project_says_what_it_is(self):
        image, package = {**RIGHT, 'key': 'right-image', 'images': [{'key': 'right-image'}]}, {**RIGHT, 'key': 'right-package', 'package': 'a.rpm'}
        def rows(*projects): data = {'tool': TOOL, 'projects': list(projects)}; return re.findall(r'^\| \[(.*?)\]', L.front(data, L.gathered(data)), re.M)
        with changed(lists=lambda key: [(pathlib.Path('1.0'), {'version': '1.0', **({'images': [{'key': key, 'name': 'Right', 'version': '1.0'}]} if key == 'right-image' else {})})]):
            self.assertEqual(rows(image, package, RIGHT), ['Right', 'Right, package of the release', 'Right, container image'])
            self.assertEqual(rows(package), ['Right'])
            self.assertEqual(rows({**package, 'what': 'the released program'}, RIGHT), ['Right', 'Right, released program'])

    def test_an_image_counts_what_is_in_it(self):
        layer = 'right.tar!/' + 'a' * 64 + '.tar!/'
        def library(ref, name, version, where, said): return {'type': 'library', 'bom-ref': ref, 'name': name, **({'version': version} if version else {}), 'evidence': {'occurrences': [{'location': layer + where, 'additionalContext': said}]}}
        old = entry('d', 'MD5', layer + 'usr/lib/libcrypto.so.3'); old['evidence']['occurrences'][0]['additionalContext'] = 'is built in, replaced by layer 3 of image 1'
        doc = document(RIGHT, '1.0', library('a', 'OpenSSL 3.5.10', '3.5.10', 'usr/lib/libcrypto.so.3', 'is built in'), library('b', 'libcrypto.so.3 (OpenSSL)', '3', 'bin/x', 'is linked with it'), old,
                       entry('c', 'SHA-256', layer + 'usr/lib/libcrypto.so.3'), entry('e', 'SHA-1', layer + 'bin/x'), entry('f', 'CN=x', layer + 'etc/a.pem', 'certificate'), entry('g', 'RSA-2048 public key', layer + 'etc/a.pem', 'related-crypto-material'))
        text = L.image_tables(doc, '##')
        self.assertIn('| `usr/lib/libcrypto.so.3` | OpenSSL | 3.5.10 | 1 |\n| `bin/x` | linked with OpenSSL |  | 1 |\n', text)
        self.assertIn('| `etc/a.pem` | 1 |  |\n', text)

    def test_the_page_of_an_image_says_which_names_only_the_file_has(self):
        layer, facts = 'right.tar!/' + 'a' * 64 + '.tar!/', {**facts_of(RIGHT, '1.0'), 'images': [{'key': key, 'name': 'Right', 'version': '1.0', 'image': 'example.com/right/right:1.0', 'sha256': 'a' * 64, 'date': '2026-12-29'} for key in ('right', 'more')]}
        def of(name, where, said='is built in'): c = entry(name + where, name, layer + where); c['evidence']['occurrences'][0]['additionalContext'] = said; return c
        def told(*entries): return L.page(RIGHT, facts, {'right': document(RIGHT, '1.0', of('SHA-256', 'bin/a')), 'more': document(RIGHT, '1.0', of('SHA-256', 'bin/a'), *entries)})
        self.assertIn(' Where no library is named, the file is a settings file, source code, or a program that does not say which library it holds or calls. A file that a later layer of the image replaces stands only in the CycloneDX file.\n', told())
        self.assertIn(' stands only in the CycloneDX file. So does `Unknown (HSalsa20)`, which the number leaves out.\n', told(of('Unknown (HSalsa20)', 'bin/a')))
        self.assertIn(' A file that a later layer of the image replaces stands only in the CycloneDX file. So do `Unknown (chosen at run time)` and `Unknown (HSalsa20)`, which the number leaves out.\n',
                      told(of('Unknown (HSalsa20)', 'bin/a'), of('Unknown (HSalsa20)', 'bin/b'), of('Unknown (chosen at run time)', 'bin/a'), of('Unknown (x)', 'bin/a', 'is built in, replaced by layer 3 of image 1')))


    def test_what_a_version_of_openssl_offers_stands_in_its_release_notes(self):
        def library(name, version, where, said): return {'type': 'library', 'bom-ref': name + where, 'name': name, 'version': version, 'evidence': {'occurrences': [{'location': where, 'additionalContext': said}]}}
        image = {**facts_of(RIGHT, '1.0'), 'images': [{'key': 'right', 'name': 'Right', 'version': '1.0', 'image': 'example.com/right/right:1.0', 'sha256': 'a' * 64, 'date': '2026-12-29'}]}
        package = {**{k: v for k, v in facts_of(RIGHT, '1.0').items() if k != 'commit'}, 'package': 'right.rpm', 'sha256': 'a' * 64}
        def told(facts, *libraries): return L.page(RIGHT, facts, {'right': document(RIGHT, '1.0', *(library(*x) for x in libraries))}).count('\n\nOf a compiled OpenSSL, this list has the version and many of its algorithms. What else that version offers stands in its [release notes](https://github.com/openssl/openssl/blob/master/NEWS.md): X25519, Ed25519 and TLS 1.3, for example, and from 3.5 on also ML-KEM, ML-DSA and SLH-DSA.\n\n')
        crypto, built, installed = 'usr/lib/libcrypto.so.3', 'is built in, by the text "OpenSSL" (ELF, x86-64, 64 bits)', 'package file: installed in this version'
        old = [('OpenSSL 3.0.22', '3.0.22', crypto, built), ('OpenSSL 3.0.22-1~deb12u2 (dpkg package)', '3.0.22-1~deb12u2', 'var/lib/dpkg/status', installed), ('libcrypto.so.3 (OpenSSL)', '3', crypto, 'is this library')]
        for facts in image, package:
            self.assertEqual(told(facts, *old), 0)
            for name in 'OpenSSL 1.1.1w', 'OpenSSL 3.4.9', 'Ruby OpenSSL 4.0.2 (RubyGems package openssl)', 'OpenSSL 3', 'OpenSSL ' + '9' * 5000 + '.5':
                self.assertEqual(told(facts, (name, name.split(' ')[-1], crypto, built)), 0, name[:60])
            for name in 'OpenSSL 3.5.10', 'OpenSSL 3.10.1', 'OpenSSL 4.0.3', 'OpenSSL 3.5.10-r0 (apk package)', 'OpenSSL 1:3.5.4-1.fc44 (rpm package)':
                self.assertEqual(told(facts, *old, (name, name.split(' ')[1], crypto, built)), 1, name)
        # One that a later layer replaces is not in the image any more.
        self.assertEqual(told(image, ('OpenSSL 3.5.9', '3.5.9', crypto, built + ', replaced by layer 9 of image 1')), 0)


class Changes(unittest.TestCase):
    """What a page says about the version before."""
    def rows(self, text): return [line for line in text.split('\n') if line.startswith('| ') and not line.startswith('| |')]

    def test_a_package_is_compared_by_its_files_and_not_by_its_name(self):
        p = {**RIGHT, 'package': 'right-{version}.rpm'}
        def of(version, offset, size, more):
            at = f'right-{version}.rpm!/content!/./usr/'
            return document(p, version, entry('a', 'SHA-256', at + 'bin/a'), entry('b', 'EC-P-384', f'{at}bin/a!/embedded-pem-at-{offset}'), entry('c' + size, 'RSA-' + size, at + 'bin/new.sh', line=int(size)), *more(at))
        library = lambda version, at: {'type': 'library', 'bom-ref': 'l' + version, 'name': f'libx {version} (rpm)', 'version': version, 'evidence': {'occurrences': [{'location': at + 'lib/x'}]}}
        asked = lambda name, at: {'type': 'library', 'bom-ref': name, 'name': name, 'evidence': {'occurrences': [{'location': at + 'req.txt', 'line': 3}]}}
        tls = lambda version, groups, at: entry('t' + version + at, f'TLS {version} settings: nginx, n.conf', at + 'n.conf', 'protocol', properties=[{'name': 'qnsqy-cbom:tls.groups', 'value': groups}])
        old = of('1.0', 100, '2048', lambda at: [entry('d', 'DES', at + 'bin/a'), entry('m', 'HMAC', at + 'bin/a'), library('1.9', at), tls('1.2', 'X25519', at), tls('1.3', 'X25519', at)])
        new = of('2.0', 999, '3072', lambda at: [entry('e', 'ML-KEM-768', at + 'bin/a'), entry('m', 'HMAC', at + 'bin/b'), library('1.10', at), asked('y >= 4, < 6 (PyPI, asked for)', at), tls('1.3', 'X25519MLKEM768 | X25519', at)])
        facts = lambda version: {**{k: v for k, v in facts_of(p, version).items() if k != 'commit'}, 'package': f'right-{version}.rpm', 'sha256': 'a' * 64}
        with changed(compared=lambda *args: {c['bom-ref'] for c in old['components'] + new['components']}):
            text = L.changes(p, (pathlib.Path('1.0'), facts('1.0'), {'right': old}), (pathlib.Path('2.0'), facts('2.0'), {'right': new}), None)
        self.assertEqual(self.rows(text), [
            '| RSA-2048, now RSA-3072 | `usr/bin/new.sh`, line 2048 | `usr/bin/new.sh`, line 3072 |',
            '| ML-KEM-768 | not in the list | `usr/bin/a`, line 1 |',
            '| DES | `usr/bin/a`, line 1 | not in the list |',
            '| libx | 1.9 | 1.10 |',
            '| y | not in the list | &#62;= 4, &#60; 6 (asked for) |',
            '| TLS 1.2, nginx | `usr/n.conf`, line 1 | not in the list |',
            '| TLS, groups in `usr/n.conf`, line 1 | X25519 | X25519MLKEM768, X25519 |'])
        self.assertIn('\nThis compares what the two lists name, so code that is only written in another way can count as a change, too. 1 entry is in both versions, but not in the same files. ', text)
        self.assertNotIn('SHA-256', text); self.assertNotIn('EC-P-384', text)

    def test_what_stood_in_tests_before_is_not_called_new_to_the_list(self):
        old, new = document(RIGHT, '1.0', entry('a', 'DES', 'tests/a.go')), document(RIGHT, '2.0', entry('a', 'DES', 'a.go'))
        with changed(compared=lambda *args: {'a'}):
            text = L.changes(RIGHT, *((pathlib.Path(v), facts_of(RIGHT, v), {'right': d}) for v, d in (('1.0', old), ('2.0', new))), None)
        self.assertEqual(len(self.rows(text)), 1); self.assertTrue(self.rows(text)[0].startswith('| DES | in the list only in tests | [a.go:1]('))
        old = document(RIGHT, '1.0', *(entry('a', 'DES', path) for path in ('scripts/a.sh', 'docs/a.md', 'scripts/b.sh', '.github/a.yml')))
        with changed(compared=lambda *args: {'a'}):
            text = L.changes(RIGHT, *((pathlib.Path(v), facts_of(RIGHT, v), {'right': d}) for v, d in (('1.0', old), ('2.0', new))), None)
        self.assertTrue(self.rows(text)[0].startswith('| DES | in the list only in documentation and the folders `scripts` and `.github` | [a.go:1]('))
        # The curve of a public key has no place of its own.
        bare = entry('a', 'DES'); del bare['evidence']
        with changed(compared=lambda *args: {'a'}):
            text = L.changes(RIGHT, *((pathlib.Path(v), facts_of(RIGHT, v), {'right': d}) for v, d in (('1.0', document(RIGHT, '1.0', bare)), ('2.0', new))), None)
        self.assertTrue(self.rows(text)[0].startswith('| DES | in the list, but without a place | [a.go:1]('))

    def test_nothing_new_is_said_in_one_sentence(self):
        doc = document(RIGHT, '1.0', entry('a', 'DES'))
        with changed(compared=lambda *args: {'a'}):
            text = L.changes(RIGHT, *((pathlib.Path(v), facts_of(RIGHT, v), {'right': doc}) for v in ('1.0', '2.0')), None)
        self.assertEqual(self.rows(text), []); self.assertIn('No algorithm, library or setting is new, gone or of another version. What the tables below leave out is left out here, too.', text)

    def test_an_image_has_one_row_for_each_new_version_of_a_library(self):
        layer = lambda sign: 'right.tar!/' + sign * 64 + '.tar!/'
        library = lambda version, at: {'type': 'library', 'bom-ref': at + version, 'name': f'libx {version}', 'version': version, 'evidence': {'occurrences': [{'location': at, 'additionalContext': 'is built in'}]}}
        old = document(RIGHT, '1.0', *(library('1.9', layer('a') + at) for at in ('bin/a', 'bin/b', 'site-packages/libx-1.9.info/M')), library('7.1', layer('a') + 'same'))
        new = document(RIGHT, '2.0', *(library('1.10', layer('b') + at) for at in ('bin/a', 'bin/b', 'site-packages/libx-1.10.info/M')), library('7.1', layer('b') + 'same'), library('3.0', layer('b') + 'more'))
        text = L.image_changes(RIGHT, *((None, {'version': v}, {'right': d}) for v, d in (('1.0', old), ('2.0', new))), None)
        self.assertEqual(self.rows(text), ['| Library | File | Before | Now |', '| libx | `bin/a`<br>`bin/b`<br>`site-packages/libx-1.10.info/M` | 1.9 | 1.10 |', '| libx | `more` | not there | 3.0 |'])


class Names(unittest.TestCase):
    spec = importlib.util.spec_from_file_location('names', HERE.parent / 'names' / 'names.py')
    N = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(N)

    def made(self, *lists):
        """The two files that come out of these lists, each a series of (name, primitive, family)."""
        def of(name, primitive, family=None): return {'type': 'cryptographic-asset', 'name': name, 'cryptoProperties': {'assetType': 'algorithm', 'algorithmProperties': {'primitive': primitive, **({'algorithmFamily': family} if family else {})}}}
        with tempfile.TemporaryDirectory() as t:
            for n, rows in enumerate(lists):
                (pathlib.Path(t) / str(n)).mkdir(); (pathlib.Path(t) / str(n) / 'a.cbom.json').write_text(json.dumps({'components': [{'type': 'library', 'name': 'a', 'components': [of(*rows[0])]}, *(of(*r) for r in rows[1:]), {'type': 'cryptographic-asset', 'name': 'k', 'cryptoProperties': {'assetType': 'certificate'}}]}))
            quiet(self.N.main, t, t); return (pathlib.Path(t) / 'names.csv').read_text(), json.loads((pathlib.Path(t) / 'names.cdx.json').read_text())

    def test_every_name_is_counted_once_for_each_entry_and_each_list(self):
        rsa, sign = ('RSA-PKCS1-1.5', 'pke', 'RSAES-PKCS1'), ('RSA-PKCS1-1.5', 'signature', 'RSASSA-PKCS1')
        table, doc = self.made([rsa, sign, sign, ('Unknown (a|b.go)', 'unknown')], [sign, ('EC, explicit', 'unknown'), ('Unknown (c)', 'unknown')])
        self.assertEqual(table.split('\n'), ['name,primitive,algorithmFamily,lists,entries', 'RSA-PKCS1-1.5,signature,RSASSA-PKCS1,2,3', 'Unknown (...),unknown,,2,2', '"EC, explicit",unknown,,1,1', 'RSA-PKCS1-1.5,pke,RSAES-PKCS1,1,1', ''])
        self.assertEqual([(c['name'], c['cryptoProperties']['algorithmProperties']['primitive']) for c in doc['components']], [('RSA-PKCS1-1.5', 'signature'), ('EC, explicit', 'unknown'), ('RSA-PKCS1-1.5', 'pke')])

    def test_a_name_that_is_no_name_is_stopped(self):
        for name in *HOSTILE, '=1+1', '-1', 'a\nb', '': self.assertRaises(SystemExit, self.made, [(name, 'hash')])


class Index(unittest.TestCase):
    """The page on which a reader finds an algorithm or a library."""
    IMAGE = {**RIGHT, 'key': 'right-image', 'images': [{'key': 'right-image', 'name': 'Right', 'image': 'example.com/right/right:{version}'}]}

    def algorithm(self, name, where='a.go', primitive='unknown', said=None, quantum='vulnerable', **more):
        made = entry(name + where, name, where, **({} if quantum == 'vulnerable' else {'properties': [{'name': 'qnsqy-cbom:quantum', 'value': quantum}]}))
        made['cryptoProperties']['algorithmProperties'] = {'primitive': primitive, **more}
        if said: made['evidence']['occurrences'][0]['additionalContext'] = said
        return made

    def library(self, name, version=None, where='a.lock', said=None, purl=None):
        return {'type': 'library', 'bom-ref': name + where, 'name': name, **({'version': version} if version else {}), **({'purl': purl} if purl else {}),
                'evidence': {'occurrences': [{'location': where, **({'additionalContext': said} if said else {})}]}}

    def made(self, *given, front=False):
        """The index of a library that holds these lists, or its front page: (project, version, entries)."""
        with tempfile.TemporaryDirectory() as t, changed(lists=lambda key, real=L.lists: real(key, pathlib.Path(t))):
            for p, version, entries in given:
                facts = facts_of(p, version)
                if 'images' in p:
                    facts = {k: v for k, v in facts.items() if k not in ('commit', 'date')}
                    facts['images'] = [{'key': p['key'], 'name': 'Right', 'version': version, 'image': 'example.com/right/right:' + version, 'sha256': 'a' * 64, 'date': '2026-12-29'}]
                store(pathlib.Path(t), p, version, document(p, version, *entries), facts)
            data = {'tool': TOOL, 'projects': list({p['key']: p for p, _, _ in given}.values())}
            return L.front(data, L.gathered(data)) if front else L.index(L.gathered(data))

    def rows(self, text, title):
        part = text.split(f'\n## {title}\n')[1].split('\n## ')[0] if f'\n## {title}\n' in text else ''
        return [r for r in part.split('\n') if r.startswith('| ')][1:]

    def test_a_name_is_split_and_nothing_of_it_is_lost(self):
        for name, facts, rows in (
                ('AES-256-GCM', {'primitive': 'ae', 'mode': 'gcm'}, [('AES-256', 'GCM')]), ('AES-CBC', {'primitive': 'block-cipher', 'mode': 'cbc'}, [('AES', 'CBC')]), ('AES-256', {'primitive': 'block-cipher'}, [('AES-256', '')]),
                ('AES-128-CBC-HMAC-SHA-256', {'primitive': 'ae', 'mode': 'cbc'}, [('AES-128', 'CBC-HMAC-SHA-256')]), ('3DES-168-CBC', {'primitive': 'block-cipher', 'mode': 'cbc'}, [('3DES', '168-CBC')]),
                ('ChaCha20-Poly1305', {'primitive': 'ae'}, [('ChaCha20-Poly1305', '')]), ('RSA-PKCS1-1.5-SHA-256-2048', {'primitive': 'signature', 'parameterSetIdentifier': '2048'}, [('RSA-PKCS1-1.5', 'SHA-256-2048'), ('RSA-2048', '')]),
                ('RSA-PSS-SHA-384', {'primitive': 'signature'}, [('RSA-PSS', 'SHA-384')]), ('RSA-4096', {'primitive': 'unknown', 'parameterSetIdentifier': '4096'}, [('RSA-4096', '')]), ('RSA', {}, [('RSA', '')]),
                ('ECDSA-P-256-SHA-256', {'primitive': 'signature'}, [('ECDSA-P-256', 'SHA-256')]), ('ECDSA-SHA-384', {'primitive': 'signature'}, [('ECDSA', 'SHA-384')]), ('ECDSA-P-384', {'primitive': 'signature'}, [('ECDSA-P-384', '')]),
                ('ECDHE-P-256', {'primitive': 'key-agree'}, [('ECDHE', 'P-256')]), ('EC-secp256k1', {'primitive': 'unknown'}, [('EC', 'secp256k1')]), ('x25519', {'primitive': 'key-agree'}, [('x25519', '')]), ('HMAC-SHA-1', {'primitive': 'mac'}, [('HMAC', 'SHA-1')]),
                ('PBKDF2-SHA3-512', {'primitive': 'kdf'}, [('PBKDF2', 'SHA3-512')]), ('SHA-512/256', {'primitive': 'hash'}, [('SHA-512/256', '')]), ('SHA3-256', {'primitive': 'hash'}, [('SHA3-256', '')]), ('BLAKE2b-256', {'primitive': 'hash'}, [('BLAKE2b-256', '')])):
            got = L.rows_of(self.algorithm(name, **facts))
            self.assertEqual(got, rows, name); self.assertEqual('-'.join(filter(None, got[0])), name)
        for name in ('ML-KEM-768', 'ML-DSA-44', 'X25519MLKEM768', 'ssh-mldsa44-ed25519'): self.assertEqual(L.rows_of(self.algorithm(name, quantum='hybrid', primitive='key-agree')), [(name, '')])

    def test_source_and_image_are_kept_apart(self):
        layer, late = 'right-image.tar!/' + 'a' * 64 + '.tar!/', 'is built in, replaced by layer 3 of image 1'
        text = self.made((RIGHT, '1.0', [self.algorithm('AES-256-GCM', primitive='ae'), self.algorithm('AES-256-CBC', primitive='block-cipher'), self.algorithm('ML-KEM-768', quantum='post-quantum'), self.algorithm('DES', 'tests/a.go'), self.library('liba 2.1 (npm)', '2.1', purl='pkg:npm/liba@2.1')]),
                         (self.IMAGE, '1.0', [self.library('OpenSSL 3.5.10-r0 (apk package)', '3.5.10-r0', layer + 'lib/apk', 'is there'), self.library('OpenSSL 3.5.10', '3.5.10', layer + 'usr/lib/libssl.so.3', 'is built in'), self.library('libssl.so.3 (OpenSSL)', '3', layer + 'usr/lib/libssl.so.3', 'is there'),
                                              self.library('GnuTLS 3.8', '3.8', layer + 'bin/x', 'is linked with it'), self.library('liby.so.2 (not known to this tool)', '2', layer + 'usr/lib/liby.so.2', 'is there'), self.algorithm('ARIA-128-CBC', layer + 'usr/lib/libssl.so.3', 'block-cipher'),
                                              self.algorithm('X25519MLKEM768', layer + 'usr/lib/libssl.so.3', quantum='hybrid'), self.algorithm('MD5', layer + 'usr/lib/libssl.so.3', 'hash', late)]))
        self.assertIn('\nMade from the newest list of each project in [the library](README.md), without tests, examples and documentation. A name leads to the page of the project, which says where the algorithm or the library stands and what is left out. ', text)
        self.assertEqual(self.rows(text, 'Post-quantum algorithms'), ['| ML-KEM-768 | [Right][right] |'])
        self.assertEqual(self.rows(text, 'Other algorithms'), ['| AES-256 | [Right][right] (CBC, GCM) |'])
        self.assertEqual(self.rows(text, 'Libraries in one or two projects'), ['| [Right][right] | liba (npm) 2.1 |'])
        self.assertEqual(self.rows(text, 'In packages and images'), ['| [Right][right-image] | liby.so.2 2; OpenSSL 3.5.10-r0 | X25519MLKEM768, ARIA |'])
        self.assertIn('\n\nThese are programs together with their libraries. A library such as OpenSSL brings many algorithms, and the project may use only a few of them. Of a compiled OpenSSL, these pages have the version and many of its algorithms. What else that version offers stands in its [release notes](', text)
        self.assertTrue(text.endswith('\n[right]: lists/right/1.0\n[right-image]: lists/right-image/1.0\n'))

    def test_only_the_newest_list_counts_and_a_broken_one_stops_nothing(self):
        text = self.made((RIGHT, '1.9', [self.algorithm('DES')]), (RIGHT, '1.10', [self.algorithm('SHA-256')]), (WRONG, '1.0', [self.algorithm('MD5'), entry('k', 'RSA-2048 private key', kind='related-crypto-material')]))
        self.assertEqual(self.rows(text, 'Other algorithms'), ['| SHA-256 | [Right][right] |'])
        self.assertTrue(text.endswith('\n[right]: lists/right/1.10\n'))

    def test_a_long_row_opens_with_a_click_and_loses_no_project(self):
        many = [{**RIGHT, 'key': f'p{n}', 'name': f'P{n}'} for n in range(10, 35)]
        text = self.made(*((p, '1.0', [self.algorithm('SHA-256'), self.library(f'libx v1.{n}', f'v1.{n}')]) for n, p in enumerate(many)))
        row, = self.rows(text, 'Other algorithms')
        self.assertEqual(re.findall(r'\[P\d+\]\[(p\d+)\]', row), [p['key'] for p in many])
        self.assertIn('[P19][p19] <details><summary>and 15 more</summary>[P20][p20], ', row); self.assertTrue(row.endswith('[P34][p34]</details> |'))
        self.assertIn('| libx | [P10][p10] (v1.0), [P11][p11] (v1.1), ', text)
        self.assertEqual(L.folded([str(n) for n in range(12)]), ', '.join(map(str, range(12))))

    def test_the_version_of_a_library(self):
        cargo, pypi = 'pkg:cargo/x', 'pkg:pypi/x'
        text = self.made((RIGHT, '1.0', [self.library('ring 0.18 (crates.io, asked for)', purl=cargo), self.library('ring 0.17.14 (crates.io)', '0.17.14', purl=cargo), self.library('ring 0.16.20 (crates.io)', '0.16.20', purl=cargo), self.library('ring >= 1 (PyPI, asked for)', purl=pypi),
                                         self.library('passlib (PyPI, version not settled)', purl=pypi), self.library('github.com/a/b (Go module, another one stands in for it, version not settled)'), self.library('X for Java 2.1 (Maven package org.x:a)', '2.1', purl='pkg:maven/org.x/a')]))
        self.assertEqual(self.rows(text, 'Libraries in one or two projects'), ['| [Right][right] | github.com/a/b; passlib (PyPI); ring (crates.io) 0.16.20, 0.17.14; ring (PyPI) &#62;= 1; X for Java 2.1 |'])

    def test_hostile_names_stay_inside_their_cell(self):
        plain, layer = None, 'right-image.tar!/' + 'a' * 64 + '.tar!/'
        for name in ['x', *HOSTILE, '[Right][right]', 'x</details>', '</summary>x']:
            alone = [self.library(f'{name} 2', '2', layer + 'a'), self.library(f'lib2 {name}', name, layer + 'a'), self.algorithm(name, layer + 'a')]
            given = [self.algorithm(name), self.algorithm('RSA-PSS-' + name), self.algorithm(name + '-SHA-256'), self.library(f'{name} 1 (npm)', '1', purl='pkg:npm/x'), self.library(f'lib {name}', name, 'b.lock'), self.library(f'y v{name} (Go module, asked for)', where='c.lock')]
            text = self.made(*(({**RIGHT, 'key': f'p{n}', 'name': f'P{n}'}, '1.0', given) for n in range(14)), (self.IMAGE, '1.0', alone), (RIGHT, '1.0', [self.library(f'{name} 3', '3'), self.library(f'lib3 {name}', name)]))
            rows = [r for r in text.split('\n') if r.startswith('|')]
            shape = ([len(re.findall(r'(?<!\\)\|', r)) for r in rows], text.count('\n'), len(re.findall(r'\[P\d+\]\[p\d+\]', text)), text.count('<details>'), text.count('</details>'))
            if plain is None: plain = shape
            self.assertEqual(shape, plain, name)
            outside = re.sub(r'(?<=\| )\[Right\]\[right(-image)?\]|\[P\d+\]\[p\d+\]|</?details>|<summary>and \d+ more</summary>', '', '\n'.join(rows))
            self.assertNotRegex(outside, r'[\[\]<>`\\$*~]|://|www\.|\u202e', name)

    def test_the_front_page_begins_with_what_a_visitor_can_do(self):
        after = [self.algorithm('ML-KEM-768', quantum='post-quantum'), self.algorithm('ML-KEM-1024', quantum='post-quantum'), self.algorithm('X25519MLKEM768', quantum='hybrid'), self.algorithm('AES-256-GCM')]
        test, layer = self.algorithm('ML-DSA-44', 'tests/a.go', quantum='post-quantum'), self.algorithm('ML-DSA-65', 'right-image.tar!/' + 'a' * 64 + '.tar!/bin/x', quantum='post-quantum', said='is built in')
        text = self.made((WRONG, '1.0', [test, self.algorithm('SHA-256')]), (RIGHT, '2.0', [*after, test]), (RIGHT, '1.0', [self.algorithm('ML-DSA-87', quantum='post-quantum')]), (self.IMAGE, '1.0', [layer]), ({**RIGHT, 'key': 'first', 'name': 'A first'}, '3.0', after[:1]), front=True)
        parts = ['# CBOM examples\n', '(INDEX.md)', 'npx qnsqy-cbom scan . --output cbom.json', '(docs/DEPENDENCY-TRACK.md)', '(docs/GITLAB.md)', '(docs/HARBOR.md)', '(names/README.md)', '(identifiers/README.md)', '(groups/README.md)', '(vectors/README.md)', '(ssh/README.md)', '\n## Lists that name a post-quantum algorithm\n', L.OTHERS, '\n## All projects\n', '\n## About these files\n', '* The projects did not make or check these files.\n', '\n\nDid a list help you? [qnsqy-cbom](']
        self.assertEqual([text.count(part) for part in parts], [1] * len(parts))
        self.assertEqual(sorted(parts, key=text.index), parts)
        self.assertIn('\n\nFrom the newest list of each source, without tests, examples and documentation. The page of a project says where each one stands and what it leaves out. ' + L.OTHERS, text)
        # A list is not the source: the page must not say that a source names none, and not promise what the settings of a project can change.
        self.assertTrue(L.OTHERS.startswith('A project that is not in this table can use one all the same: ')); self.assertTrue(L.OTHERS.endswith(' when no list of groups is set.')); self.assertNotIn('in the source\n', text)
        # The newest list of each source, without tests, and with a link to its page.
        self.assertEqual(self.rows(text, 'Lists that name a post-quantum algorithm'), ['| [A first](lists/first/3.0) | 3.0 | ML-KEM-768 |', '| [Right](lists/right/2.0) | 2.0 | ML-KEM-768, ML-KEM-1024, X25519MLKEM768 |'])
        self.assertEqual(self.rows(text, 'All projects')[1:3], ['| [Right](lists/right/2.0) | 2.0 | [right.cbom.json](lists/right/2.0/right.cbom.json) | [1.0](lists/right/1.0) |', '| [Right, container image](lists/right-image/1.0) | 1.0 | [right-image.cbom.json](lists/right-image/1.0/right-image.cbom.json) |  |'])
        self.assertNotIn('Post-quantum', self.made((WRONG, '1.0', [test]), front=True))
        for name in HOSTILE:
            row, = self.rows(self.made((RIGHT, '1.0', [self.algorithm(name, quantum='hybrid')]), front=True), 'Lists that name a post-quantum algorithm')
            self.assertEqual(len(re.findall(r'(?<!\\)\|', row)), 4, name); self.assertNotRegex(row.replace('[Right](lists/right/1.0)', ''), r'[\[\]<>`\\$*~]|://|www\.|\u202e', name)

    def test_every_link_leads_somewhere(self):
        def anchors(text): return {re.sub(r'[^\w -]', '', h.lower()).replace(' ', '-') for h in re.findall(r'^#+ (.+)$', text, re.M)}
        root, seen = HERE.parent, 0
        for page in sorted([*root.glob('*.md'), *root.glob('docs/*.md'), *root.glob('tools/*.md'), *root.glob('names/*.md'), *root.glob('identifiers/*.md'), *root.glob('groups/*.md'), *root.glob('vectors/*.md'), *root.glob('vectors/*/*.md'), *root.glob('ssh/*.md'), *root.glob('*/*/README.md'), *root.glob('lists/*/*/README.md')]):
            text = page.read_text(encoding='utf-8')
            for link in re.findall(r'\]\((?!https://)([^)]*)\)', text) + re.findall(r'^\[[\w-]+\]: (.+)$', text, re.M):
                name, _, part = link.partition('#'); at = (page.parent / name).resolve() if name else page; seen += 1
                self.assertTrue(at.exists() and at.is_relative_to(root), f'{page.relative_to(root)}: {link}')
                if part: self.assertIn(part, anchors(at.read_text(encoding='utf-8')), f'{page.relative_to(root)}: {link}')
        self.assertGreater(seen, 100)

    def test_an_address_that_stands_in_our_texts_still_leads_to_its_list(self):
        for at in ('artifact-keeper/1.13.5', 'ccf/7.0.13', 'cloudstack/main-2358f5f', 'harbor/2.16.0', 'thunderid/main-18e4f2d'):
            page, key = HERE.parent / at / 'README.md', at.split('/')[0]
            self.assertEqual([x.name for x in page.parent.iterdir()], ['README.md'], at)
            links = re.findall(r'\]\((.*?)\)', page.read_text(encoding='utf-8')); self.assertEqual(links, [f'../../lists/{at}', f'../../lists/{at}/{key}.cbom.json'])
            for name in ('README.md', f'{key}.cbom.json'): self.assertTrue((page.parent / links[0] / name).is_file(), at)

    def test_every_name_leads_to_a_page(self):
        text = (HERE.parent / 'INDEX.md').read_text(encoding='utf-8')
        leads = dict(re.findall(r'^\[([\w-]+)\]: (.+)$', text, re.M))
        self.assertEqual({key: at for key, at in leads.items() if L.lists(key)[0][0] == HERE.parent / at}, leads)
        self.assertEqual(set(re.findall(r'\]\[([\w-]+)\]', text)), set(leads))
        for at in leads.values(): self.assertTrue((HERE.parent / at / 'README.md').is_file(), at)


if __name__ == '__main__': unittest.main()
