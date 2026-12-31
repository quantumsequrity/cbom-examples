# What 479 names from JOSE, SSH and object identifiers stand for

`HS256`, `ssh-rsa` and `1.2.840.113549.1.1.11` are names that other standards give to an algorithm. The [cryptography registry of CycloneDX](https://cyclonedx.org/registry/cryptography/) has names of its own. This table says for each identifier what it denotes, which name of the registry fits, and what else has to be known. It answers a question in [issue 1279 of the CycloneDX specification](https://github.com/CycloneDX/specification/issues/1279).

* [identifiers.csv](identifiers.csv): the 479 identifiers, one in each row.
* [ssh.json](ssh.json): the names of SSH as an entry for a protocol, in the form that the registry already uses for TLS, IKE and IPsec. It fits the schema of the branch `2.0-dev`.
* [check.py](check.py): compares both files with the official lists, the documents and the registry.

All of it is from 30 December 2026.

## Which identifiers are in it

* **JOSE**: all 67 names in the list of IANA.
* **SSH**: all 106 names for key exchange, public keys, ciphers and MACs in the lists of IANA, and 39 more that OpenSSH 10.7 has.
* **Object identifiers**: all 98 in the register of NIST for hash functions, ciphers, signatures and ML-KEM, all 55 and all 35 in the two lists of IANA for certificates and for S/MIME, and 79 from PKCS #1, #5 and #12 and from the RFCs for X.509 and CMS.

NIST's [table of transitions](https://csrc.nist.gov/projects/crypto-transitions/timelines) of 30 December 2026 comes with a [data file](https://csrc.nist.gov/csrc/media/Projects/crypto-transitions/data/crypto-status.json) that names algorithms by object identifier, by their names at IANA and by the registry of CycloneDX. All 98 object identifiers of algorithms and 31 names of JOSE in it have a row here, in the same family. One is different: NIST lists `id-ecPublicKey` under three algorithms, this table under none. The 15 identifiers of curves in that file have no row here. NIST gives the short name, `AES-GCM`, this table the name of the one identifier, `AES-128-GCM`.

## Where they belong

| | Alias | Alias with parameters | Protocol-specific mapping | No algorithm name | All |
|---|---|---|---|---|---|
| JOSE | 43 | 18 | 4 | 2 | 67 |
| SSH | 89 | 4 | 42 | 10 | 145 |
| Object identifiers | 151 | 72 | 33 | 11 | 267 |
| All | 283 | 94 | 79 | 23 | 479 |

* **Alias**: the identifier is one algorithm with everything fixed. `HS256` is `HMAC-SHA-256-256`.
* **Alias with parameters**: one algorithm, but something stands elsewhere. `id-RSASSA-PSS` leaves the hash, the mask and the salt to its parameters. The column `needed` says what is open and where it stands.
* **Protocol-specific mapping**: several algorithms in one name, or a name whose meaning depends on the field. `curve25519-sha256` is `x25519 + SHA-256`. `ssh-rsa` is a signature with SHA-1 in one field and only a key in another.
* **No algorithm name**: `none`, a signal like `ext-info-c`, a key of any use (`id-ecPublicKey`), or an identifier that is obsolete or not defined.

Names of the registry with a ` + ` between them are parts. `A128CBC-HS256` is one algorithm by its definition, an authenticated cipher. The registry has names for its two parts, `AES-128-CBC-PKCS7 + HMAC-SHA-256-128`, and none for the whole. The column `missing` says so.

## What to look out for

* **An absent field has a meaning.** In the parameters of OAEP and PSS it stands for SHA-1, in those of PBKDF2 for HMAC with SHA-1, in those of GCM, CCM and GMAC for a tag of 12 octets. In JOSE and SSH the tag of GCM has 16 octets. A PSS key without any parameters is different: it fixes neither hash nor salt ([RFC 4055](https://www.rfc-editor.org/rfc/rfc4055), section 3.3).
* **Two names of the registry fit two families.** `RSA-PKCS1-1.5` is in RSASSA-PKCS1 and in RSAES-PKCS1, and `ChaCha20` is in ChaCha and in ChaCha20. An alias has to say which family it means.
* **A name can look like another algorithm.** `chacha20-poly1305@openssh.com` is not the `ChaCha20-Poly1305` of RFC 8439. It has two keys and a nonce of 64 bits.
* **The same name stands in more than one list.** `none` is in three, `AEAD_AES_128_GCM` in two. An alias has to say which list it comes from.
* **Some have a name in the registry already.** The Concat KDF of JOSE is the single-step KDF of NIST with a hash ([SP 800-56A Rev. 2](https://doi.org/10.6028/NIST.SP.800-56Ar2), section 5.8.1.2.1): `SP800_56C_OneStep-SHA-256`, see [issue 857](https://github.com/CycloneDX/specification/issues/857). `id-kdf-kdf3` is the same function, and `id-kdf-kdf2` is `ANSI-KDF-X9.63`.
* **A number in a name can mislead.** `diffie-hellman-group1-sha1` uses Oakley Group 2. `blowfish-cbc` has a key of 128 bits, `blowfish-ctr` one of 256. The 256 in `id-alg-AES-SIV-CMAC-aead-256` counts two keys of AES-128.
* **The hash at the end of a composite signature is the one over the whole message.** `id-MLDSA65-ECDSA-P256-SHA512` signs its ECDSA part with SHA-256 ([RFC 10073](https://www.rfc-editor.org/rfc/rfc10073), section 6).
* **Three identifiers are not in the document that their list names**: `spki-sign-rsa`, `spki-sign-dss` and `id-alg-eccsi-with-sha256`.

## What the registry has no name for

98 identifiers need something that the registry of today does not have. The column `missing` says what. The largest groups:

| Identifiers | What is missing |
|---|---|
| 14 HPKE names of JOSE | names for the KEMs, such as DHKEM(P-256, HKDF-SHA256) |
| 13 `gss-...` names of SSH | a name for the GSS-API mechanism that proves who the server is |
| 12 composite KEMs, `id-MLKEM768-X25519-SHA3-256` and others | a family for composite ML-KEM, as there is one for composite ML-DSA |
| 11 `diffie-hellman-group-exchange-sha256`, `dhpublicnumber` and others | a place for the length of a group without a name |
| 6 of PKCS #12 | a family for its encryption with a password |
| 6 `id-shake128-len`, `id-KMAC128` and others | a place for the length of the output |
| 5 `A128CBC-HS256`, `chacha20-poly1305@openssh.com` and others | one name for a cipher and a MAC that belong together |
| 5 `dhSinglePass-cofactorDH-sha256kdf-scheme` and others | a place for the cofactor method |
| 5 `id-alg-dhPop-sha256` and others | a name for the signature with a Diffie-Hellman key |
| 4 `rsaEncryption`, `ssh-rsa`, `id-ecPublicKey` and one more | a name for a key of any use ([issue 1180](https://github.com/CycloneDX/specification/issues/1180)) |

## Check it

```
python3 -I identifiers/check.py FOLDER
```

It loads the official lists, the data file of NIST, the documents and both branches of the registry (`master` and `2.0-dev`) into FOLDER. Then it looks whether the lists and the table have the same names, whether each identifier stands in the section that its row names, whether each number follows from its definition, and whether each name fits a pattern of the registry. No program can check what an identifier means. That was read in the documents, twice, the second time without sight of the first.

## What it does not say

* The registry changes. The names fit the branch `master` of 8 December 2026. Most of them fit `2.0-dev` of 25 November 2026 too. That branch does not have the names for composite ML-DSA and HSS yet, and it has other patterns for PBES1, PBES2 and FFDH.
* `{kem}` in a name of HPKE stands where the registry has no name for the KEM.
* The length of a key of RSA or DSA is not counted as open. [RFC 9864](https://www.rfc-editor.org/rfc/rfc9864), section 6.1, says about RSA that there are different points of view on it.
* When PBES1 or PBES2 comes with a fixed cipher, the length of the derived key (`dkLen`) is fixed too. It is left out of the name, because a single number at the end could also be the iterations.
* TLS, IKE and IPsec are not in the table: the registry has entries for them. Curves are not in it either: the registry has a field for their numbers.
* COSE, OpenPGP and national algorithms such as ARIA, Camellia, GOST and SM are not in it.

CycloneDX, IANA, NIST and OpenSSH did not make or check these files. Something is wrong? [Tell us](https://github.com/quantumsequrity/cbom-examples/issues).
