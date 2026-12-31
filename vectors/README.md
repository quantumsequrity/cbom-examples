# Test vectors for suites above 128 bits

Some specifications define a suite above the 128-bit level and have no test vector for it. These folders have vectors for such suites, and for three suites that no RFC defines yet. At least two programs that share no code computed each set.

| Folder | Suites | Defined in | Vectors | Same values from |
|---|---|---|---|---|
| [hpke-p384](hpke-p384) | HPKE with DHKEM(P-384, HKDF-SHA384) | [RFC 9180](https://www.rfc-editor.org/rfc/rfc9180), [draft-ietf-hpke-hpke](https://datatracker.ietf.org/doc/draft-ietf-hpke-hpke/) | 24 | OpenSSL and the working group's reference code. Go, CIRCL and BoringSSL for the modes and algorithms that they have. [Run](https://github.com/quantumsequrity/qnsqy-cbom-tests/actions/runs/52820314452) |
| [key-blinding-ed448](key-blinding-ed448) | Key blinding with Ed448 and Ed448ph | [draft-irtf-cfrg-signature-key-blinding](https://datatracker.ietf.org/doc/draft-irtf-cfrg-signature-key-blinding/) | 8 | Two programs. OpenSSL accepts the signatures under the blinded key. [Run](https://github.com/quantumsequrity/qnsqy-cbom-tests/actions/runs/52824182759) |
| [spake2](spake2) | SPAKE2 with P-384, P-521 and edwards448, and with edwards25519 | [RFC 9382](https://www.rfc-editor.org/rfc/rfc9382) | 20 | Two programs, and OpenSSL for P-384 and P-521. [Run](https://github.com/quantumsequrity/qnsqy-cbom-tests/actions/runs/52823244339) |
| [vrf](vrf) | ECVRF with P-384 and SHA-384 (TAI and SSWU), and with P-521 and SHA-512 (SSWU) | A proposal, by the rules of [RFC 9381](https://www.rfc-editor.org/rfc/rfc9381) | 9 | Two programs. [Run](https://github.com/quantumsequrity/qnsqy-cbom-tests/actions/runs/52829565505) |

Each folder has the program that makes its vectors. Before it makes new ones, it has to give back the vectors that the document already has for its other suites.

All keys here are public. Use them for tests only.

Which documents of CFRG have a suite above 128 bits, and which of these lack a vector: [the table](../groups/documents.csv), with [its page](../groups/README.md).
