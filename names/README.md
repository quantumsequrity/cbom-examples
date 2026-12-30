# Names of algorithms

Every name of an algorithm in the lists of this library, with its primitive and its family in the words of CycloneDX 1.7. This is a snapshot: the 117 lists of 30 December 2026, at commit [aaf0b31](https://github.com/quantumsequrity/cbom-examples/tree/aaf0b31/lists).

* [names.csv](names.csv) has one row for each pair of name and primitive. `lists` says in how many lists it stands, `entries` how often in all of them together.
* [names.cdx.json](names.cdx.json) is one CycloneDX 1.7 list with each of these 425 pairs once, to load into a program.

It is good for testing how a program matches names. Does it find `ECDSA-P-256-SHA-256` when its own table says `ECDSA`? Does it keep `RSA-PKCS1-1.5` for signatures apart from the same name for encryption?

[qnsqy-cbom](https://github.com/quantumsequrity/qnsqy-cbom) 1.2.0 made all lists, so these are the names that it writes. All names that begin with `Unknown (` are the one row `Unknown (...)`, and it is not in the second file. The tests of the projects are counted too.

Make it again from the lists as they are now:

```
python3 -I names/names.py lists names
```
