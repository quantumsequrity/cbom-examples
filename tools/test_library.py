#!/usr/bin/env python3
"""Tests of library.py with hostile and with broken input. Nothing is fetched and nothing in the library is changed.

  python3 -I tools/test_library.py"""
import contextlib, copy, importlib.util, io, json, pathlib, re, sys, tempfile, types, unittest, unittest.mock, urllib.error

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
            self.assertEqual((code, out.read_text()), (0, 'due=[{"key": "right", "ref": "v1.0"}]\n'))
            self.assertIn('wrong: left out, no release that fits the table', said)

    def test_a_scan_that_fails_leaves_nothing_behind_and_says_no_name(self):
        def fetch(p, version, ref, work): (work / 'x').mkdir(); return work, 'x', facts_of(p, version)
        def fails(*args): raise ValueError('secret-name.pem')
        with tempfile.TemporaryDirectory() as t, changed(fetch=fetch, scan=fails, load=lambda: {'tool': TOOL, 'projects': [RIGHT]}):
            code, said = self.run_main('one', 'right', '--ref', 'v1.0', '--tool', '/bin/true', '--out', t)
            self.assertEqual((code, list(pathlib.Path(t).iterdir())), (1, []))
            self.assertEqual(said, 'right: left out, an error of the kind ValueError\n')

    def test_one_bad_list_does_not_stop_the_others(self):
        with tempfile.TemporaryDirectory() as t, changed(ROOT=pathlib.Path(t) / 'library', valid=lambda file, program: None):
            came = pathlib.Path(t) / 'came'
            store(came / 'list-wrong', WRONG, '1.0', document(WRONG, '1.0', entry('a', 'RSA-2048 private key', kind='related-crypto-material')), facts_of(WRONG, '1.0'))
            store(came / 'list-right', RIGHT, '1.0', document(RIGHT, '1.0', entry('a', 'SHA-256')), facts_of(RIGHT, '1.0'))
            # A job that brings a list of another project is not listened to.
            store(came / 'list-wrong', RIGHT, '9.0', document(RIGHT, '9.0', entry('a', 'SHA-1')), facts_of(RIGHT, '9.0'))
            _, said = quiet(L.take, {'tool': TOOL, 'projects': [WRONG, RIGHT]}, came, lambda: 'program', None)
            self.assertEqual(sorted(str(f.relative_to(L.ROOT)) for f in L.ROOT.rglob('*') if f.is_file()), ['right/1.0/right.cbom.json', 'right/1.0/source.json'])
            self.assertIn('1 taken in, 1 left out', said)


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

    def test_tests_are_left_out(self):
        facts = facts_of(RIGHT, '1.0', tests={'a.rs': [[10, 20], [30, 40]]})
        text = self.shown(facts, *(entry(str(n), f'SHA-{n}', where, line=n) for n, where in ((1, 'a_test.go'), (2, 'tests/a.go'), (3, 'docs/a.md'), (5, 'a.rs'), (15, 'a.rs'), (25, 'a.rs'), (30, 'a.rs'), (41, 'a.rs'))))
        self.assertEqual(re.findall(r'^\| (SHA-\d+) ', text, re.M), ['SHA-25', 'SHA-41', 'SHA-5'])

    def test_where_tests_stand_in_a_file(self):
        rust = ['use x;', '#[cfg(test)]', '#[allow(x)]', '// why', 'mod tests {', '    let a = r#"{', '}', '"#;', '}', '', 'fn real() {', '}', '#[cfg(test)]', 'use y;', '#[cfg(test)]', 'pub(crate) mod more {', '}', '']
        self.assertEqual(L.rust_tests(rust), [[2, 9], [15, 17]])
        erlang = ['-ifdef(TEST).', 'a.', '-endif.', '-ifdef(X).', '-ifdef(TEST).', '-ifdef(Y).', '-endif.', '-else.', 'b.', '-endif.', '-endif.', '-ifndef(TEST).', 'c.', '-endif.']
        self.assertEqual(L.erlang_tests(erlang), [[1, 3], [5, 8]])

    def test_an_image_counts_what_is_in_it(self):
        layer = 'right.tar!/' + 'a' * 64 + '.tar!/'
        def library(ref, name, version, where, said): return {'type': 'library', 'bom-ref': ref, 'name': name, **({'version': version} if version else {}), 'evidence': {'occurrences': [{'location': layer + where, 'additionalContext': said}]}}
        old = entry('d', 'MD5', layer + 'usr/lib/libcrypto.so.3'); old['evidence']['occurrences'][0]['additionalContext'] = 'is built in, replaced by layer 3 of image 1'
        doc = document(RIGHT, '1.0', library('a', 'OpenSSL 3.5.10', '3.5.10', 'usr/lib/libcrypto.so.3', 'is built in'), library('b', 'libcrypto.so.3 (OpenSSL)', '3', 'bin/x', 'is linked with it'), old,
                       entry('c', 'SHA-256', layer + 'usr/lib/libcrypto.so.3'), entry('e', 'SHA-1', layer + 'bin/x'), entry('f', 'CN=x', layer + 'etc/a.pem', 'certificate'), entry('g', 'RSA-2048 public key', layer + 'etc/a.pem', 'related-crypto-material'))
        text = L.image_tables(doc, '##')
        self.assertIn('| `usr/lib/libcrypto.so.3` | OpenSSL | 3.5.10 | 1 |\n| `bin/x` | linked with OpenSSL |  | 1 |\n', text)
        self.assertIn('| `etc/a.pem` | 1 |  |\n', text)


if __name__ == '__main__': unittest.main()
