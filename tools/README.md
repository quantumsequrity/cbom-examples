# How the lists are made

[`projects.json`](projects.json) names the projects, and [`library.py`](library.py) makes a list and a page for each of them, in the folder `lists/KEY/VERSION`. It needs Python 3.12 or newer and git. For container images it also needs [skopeo](https://github.com/containers/skopeo).

```
python3 -I tools/library.py newer          # which projects have a version that the library lacks
python3 -I tools/library.py one harbor     # one project from start to end
python3 -I tools/library.py pages          # write all pages, the front page and INDEX.md again
python3 -I tools/library.py check          # check all lists
python3 -I tools/test_library.py           # test the program with hostile and broken input
python3 -I tools/site.py                   # write the website into the folder site
python3 -I tools/test_site.py              # test the website with hostile input, and every link in it
```

`one` finds the newest version, fetches it, scans it with the released [qnsqy-cbom](https://github.com/quantumsequrity/qnsqy-cbom) (loaded and compared with the SHA-256 in `projects.json`), cleans the list, checks it and writes the page. Nothing of a scanned project is ever run.

## Add a project

Add an entry to `projects.json` and one to [`web/about.json`](web/about.json), and run `one` with its key. The second one is for the website: a few words on what the project is, and what brings its TLS (`Go`, `OpenSSL`, `Java`, or nothing when it is something else). `Go` stands with the version in the `go.mod` of the project, such as `Go 1.27`, because a program keeps what that version does, however new the Go is that builds it.

| Field | Meaning |
|---|---|
| `key` | the folder and the name of the list: small letters, digits and hyphens |
| `name` | the name on the page and in the list |
| `about` | a few words on what the project is, when its name does not say it |
| `repo` | `owner/repository` on GitHub |
| `find` | where its newest version is: `release` (GitHub releases without prereleases), `tag` or `branch` |
| `tag` | the form of a tag, with `{version}` in it |
| `version` | a pattern for the version, when it is not one to five numbers with dots, or to stay on one line of versions |
| `branch` | the branch, for `find: branch`. A new list of it is made after 30 days |
| `folder` | scan only this folder of the source, `what` says in words what it is |
| `package` | scan this file of the release and not the source, with `{version}` in its name. `what` says what it is, when it is no package |
| `unpack` | `true`: unpack the package first. For a tar archive with more than 1 GB in it |
| `images` | scan these container images and not the source. Each has `key`, `name` and `image` (with `{version}`), and `repo` and `tag` when it has versions of its own |
| `ignore`, `deep` | the options of the same name for the scan |
| `without` | what the page leaves out besides the usual places: words for the page, or a folder between two backticks, each with a pattern for the paths. Under a usual word, such as `tests`, a pattern is added to the usual one |
| `keep` | a pattern for code of the project that the usual patterns take for a test, an example or a script |

## What is left out

A list in this library names, it does not judge: it holds no findings and no remark on how good an algorithm, a setting or a library is. `RATES` in `library.py` holds those remarks, and one that nobody has sorted yet is left out, too. A list holds no private keys, keystores, password hashes, signatures and mail addresses either, and it does not name the places of private keys and passwords. Where a certificate names a mail address, or the first or last name of a person in a field of its own, the list says "(left out)" there. Everything else stands in the list as the program wrote it. Something in it is wrong? [Tell us](https://github.com/quantumsequrity/qnsqy-cbom/issues), and the next version of the program corrects the list.

The tables on a page show the code of a project. They leave out tests, benchmarks, examples, documentation and the folders `scripts` and `.github`, wherever such places stand, and one sentence on each page says what is left out there and what only the file has. `ASIDE` in `library.py` holds the patterns. They look at the names of folders and at clear beginnings and endings of a file, because any other word in the name of a file says nothing: `ssl_sample.c` and `proof.go` are code.

Before a list comes in, it is checked against the official schema of CycloneDX, and it is refused when a private key, a password hash, a signature, a finding, a mail address or such a name is left in it.

## The website

[`site.py`](site.py) makes a website from the lists: a page for each project, for each algorithm and for each library, the index of the search field, and the facts that a search for data reads (schema.org `Dataset`). It writes into the folder `site`, which is not kept in git. The same lists give the same files, byte for byte. The style, the script of the search field, the icon and the words on the projects stand in [`web`](web).

Some places of post-quantum algorithms we have looked up in the source ourselves. They stand under `further` in [`web/about.json`](web/about.json), with the commit of the list, and the website leads to them. When such a project has a newer list, or its list has a post-quantum name itself, `test_site.py` stops and names the entry: look at the source again, then change the entry or take it away.

To see it on your own device:

```
python3 -I tools/site.py
python3 -I -m http.server 8000 --bind 127.0.0.1 --directory site
```

[A workflow](../.github/workflows/pages.yml) tests and builds it on every push to `main`. It puts it on GitHub Pages only when the variable `WEBSITE` of the repository is `on`.

## Every night

[A workflow](../.github/workflows/nightly.yml) looks for newer versions, scans each project in a job of its own, checks the lists again, with [cyclonedx-cli](https://github.com/CycloneDX/cyclonedx-cli) too, and pushes them to the branch `nightly`. A person looks at that branch before it comes into `main`. A project that fails is left out, the others go on, and the next night tries it again.

## A new version of qnsqy-cbom

Put its number and the two SHA-256 into `tool` in `projects.json`. The next night makes the list of the newest version of each project again. Started by hand with `older`, the workflow makes the lists of the older versions again, too.
