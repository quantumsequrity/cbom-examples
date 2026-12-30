# Which groups and curves are fixed: the documents of CFRG and 116 open-source projects

Four tables of 30 December 2026. They came out of a question of the research group CFRG: [which suites with larger classical keys should come first](https://mailarchive.ietf.org/arch/browse/cfrg/?q=%22Preparing%20for%20classical%20public-key%20security%20degradation%22), and is a group parameter hardcoded to a single 256-bit curve anywhere?

* [documents.csv](documents.csv): all 25 RFCs and all 19 active drafts of the group. Which groups have a suite, how high the largest one goes, and the section that says so.
* [tls.csv](tls.csv): every list of TLS groups in the code or in the shipped settings of 116 open-source projects, with version, commit, file and line. Settings that leave the choice to the TLS library stand there too.
* [keys.csv](keys.csv): signature keys that the programs make themselves (certificates of a built-in CA, keys for tokens, SSH host keys), with the curve and who can change it. Keys with ML-DSA stand there too.
* [projects.csv](projects.csv): the 116 projects, and whether each one has a list of TLS groups of its own.

## The documents

| | RFCs | Active drafts |
|---|---|---|
| All | 25 | 19 |
| No classical group in it | 13 | 7 |
| A suite above 128 bits, or the group is a parameter | 10 | 6 |
| All suites stop at about 128 bits | 2 | 6 |

* **RFC 9381 (VRF)** has curve suites for P-256 and edwards25519 only. Its RSA suites leave the length of the modulus open. Section 7.10 says how a later document can add a suite.
* **RFC 9807 (OPAQUE)** takes the group as a parameter, but all three recommended configurations and all test vectors are at 128 bits.
* The six drafts: Sigma protocols, Fiat-Shamir, BBS signatures, blind BBS signatures, BBS per verifier linkability and BLS signatures. The last four use BLS12-381.
* Fixed outside a suite: the constants of the Sigma protocols and Fiat-Shamir ([issue 183](https://github.com/mmaker/draft-irtf-cfrg-sigma-protocols/issues/183) names them), and the name of the BLS12-381 suite in the tags of blind BBS signatures (sections 5.3.2 and 5.3.8) and of BBS per verifier linkability (section 9.2). BBS signatures itself takes its curve from the suite.
* A larger suite without a test vector: P-384 in RFC 9180 (HPKE), P-384, P-521 and edwards448 in RFC 9382 (SPAKE2), Ed448 in the draft on key blinding.
* The column with the test vectors is read by hand, twice.

## Who builds on them

The active drafts and the RFCs that reference these eight documents normatively, from the IETF Datatracker on 30 December 2026. The link in the first column shows the state of today.

| Document | Drafts of IETF working groups | Drafts of CFRG | Individual drafts |
|---|---|---|---|
| [RFC 9381 (VRF)](https://datatracker.ietf.org/doc/rfc9381/referencedby/) | [draft-ietf-keytrans-protocol](https://datatracker.ietf.org/doc/draft-ietf-keytrans-protocol/) | none | [draft-santhoshmohan-keytrans-private-labels](https://datatracker.ietf.org/doc/draft-santhoshmohan-keytrans-private-labels/) |
| [BBS signatures](https://datatracker.ietf.org/doc/draft-irtf-cfrg-bbs-signatures/referencedby/) | [draft-ietf-jose-json-proof-algorithms](https://datatracker.ietf.org/doc/draft-ietf-jose-json-proof-algorithms/), [draft-ietf-jose-jwp-modular-bbs](https://datatracker.ietf.org/doc/draft-ietf-jose-jwp-modular-bbs/) | Blind BBS, BBS per verifier linkability | none |
| [Blind BBS signatures](https://datatracker.ietf.org/doc/draft-irtf-cfrg-bbs-blind-signatures/referencedby/) | [draft-ietf-jose-jwp-modular-bbs](https://datatracker.ietf.org/doc/draft-ietf-jose-jwp-modular-bbs/) | BBS per verifier linkability | none |
| [Sigma protocols](https://datatracker.ietf.org/doc/draft-irtf-cfrg-sigma-protocols/referencedby/) | none | Blind BBS, BBS per verifier linkability | [draft-cllz-cfrg-ecdsa-pop](https://datatracker.ietf.org/doc/draft-cllz-cfrg-ecdsa-pop/), [draft-schlesinger-mole-ec-act](https://datatracker.ietf.org/doc/draft-schlesinger-mole-ec-act/) |
| [Fiat-Shamir](https://datatracker.ietf.org/doc/draft-irtf-cfrg-fiat-shamir/referencedby/) | none | Sigma protocols, blind BBS, BBS per verifier linkability | [draft-cllz-cfrg-ecdsa-pop](https://datatracker.ietf.org/doc/draft-cllz-cfrg-ecdsa-pop/), [draft-schlesinger-mole-ec-act](https://datatracker.ietf.org/doc/draft-schlesinger-mole-ec-act/) |
| [BLS signatures](https://datatracker.ietf.org/doc/draft-irtf-cfrg-bls-signature/referencedby/) | none | none | [draft-premont-lamps-drl-stapling](https://datatracker.ietf.org/doc/draft-premont-lamps-drl-stapling/), [draft-reddy-wimse-aggregate-signatures](https://datatracker.ietf.org/doc/draft-reddy-wimse-aggregate-signatures/) |
| [RFC 9807 (OPAQUE)](https://datatracker.ietf.org/doc/rfc9807/referencedby/) | none | none | [draft-santesson-r2ps](https://datatracker.ietf.org/doc/draft-santesson-r2ps/) |
| [BBS per verifier linkability](https://datatracker.ietf.org/doc/draft-irtf-cfrg-bbs-per-verifier-linkability/referencedby/) | none | none | none |

## TLS groups in the projects

* 23 of 116 projects have a list of TLS groups of their own. 12 of these name a hybrid with ML-KEM, 11 do not.
* In 8 of the 23, no classical group is larger than 256 bits.
* 6 of the 11 say in the file which recipe the line came from: [a blog post of Cloudflare](https://blog.cloudflare.com/exposing-go-on-the-internet/) (2016), [cryptopasta](https://github.com/gtank/cryptopasta) (2016), [golang-tls](https://github.com/denji/golang-tls) (2017), the settings page cipherli.st, and a post about SSL Labs that [go-swagger](https://github.com/go-swagger/go-swagger) wrote into every server that it generated from version 0.8.0 (December 2016) to 0.36.
* 47 of the 116 are Go programs, and 38 of them have no list of their own. For these the library decides: since Go 1.26.12 and 1.27.5 (8 December 2026) it puts P-384 before X25519 and P-256, after the hybrid.

## Signature keys in the projects

* 43 of 116 projects make signature keys on an elliptic curve. 20 of them make a P-256 key without being asked, and in 17 we found at least one of these without a setting. 13 make a P-384 or P-521 key without being asked.
* 12 projects make keys with ML-DSA, and 4 of these do it without being asked.
* Often the operator can bring a certificate or key of their own instead. The table is about the key that the program makes.

## Check it

```
python3 -I groups/check.py
```

It opens every named line at its source and counts the numbers above again.

## What it does not say

* A list can be changed by a setting. The column `setting` has its name where there is one.
* A project can have several parts. Each row says which part it is about: a server, a client, or the connection between two parts.
* We searched the source of each project. A curve that is only the default of a library stands in the source of that library, and a list that a project puts together from other names stands complete only in the running program.
* `fixed` in keys.csv means that we found no setting. The table has at most three uses for each project.
* The set has servers, databases, proxies and tools. There are no wallets, messengers or browsers in it.

The projects did not make or check these files. Something is wrong? [Tell us](https://github.com/quantumsequrity/cbom-examples/issues). [qnsqy-cbom](https://github.com/quantumsequrity/qnsqy-cbom), our open-source scanner, made the [lists](../README.md) that led to these projects; a search over their source and our own reading of each line made these tables.
