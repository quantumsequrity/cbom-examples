# SSH Example
[bom.json](bom.json) shows the keys, a certificate and the settings of an OpenSSH server in a CBOM (CycloneDX 1.7, valid against the schema).
It is made for the open question https://github.com/CycloneDX/bom-examples/issues/61 and is not the output of a scanner, unlike the lists of the projects.

The keys and the certificate are public test files of OpenSSH 10.7, from
https://github.com/openssh/openssh-portable/tree/V_10_7_P2/regress/unittests/sshkey/testdata. Check the values with
`ssh-keygen -l -f FILE` and `ssh-keygen -L -f FILE`: version 10.6 reads all of them, version 10.2 does not know the hybrid key.
The example holds fingerprints and no key.

| Place | What it is | How it is written | Test file |
|---|---|---|---|
| `/etc/ssh/sshd_config` | settings of the server | `protocol` of the type `ssh` | written for this example, see below |
| `/etc/ssh/ssh_host_ed25519_key.pub` | host key | `public-key` | `ed25519_2.pub` |
| `/etc/ssh/ssh_host_mldsa44_ed25519_key.pub` | hybrid host key: ML-DSA-44 and Ed25519 | `public-key` | `mldsa44_ed25519_1.pub` |
| `/etc/ssh/user_ca.pub` | key of the authority for users | `public-key` | `rsa_2.pub` |
| `/var/lib/user1/.ssh/id_ed25519` | private key with a passphrase | `private-key` with `securedBy` | `ed25519_1_pw` |
| `/var/lib/user1/.ssh/id_rsa-cert.pub` | certificate of a user, with principals, options and dates, expired | `certificate` with the format `OpenSSH`, and the key inside as `public-key` | `rsa_1_sha512-cert.pub` |
| `/var/lib/user1/.ssh/authorized_keys` | key store | `file` that depends on its keys | `ed25519_1.pub`, the options are written for this example |

The settings:

```
HostKey /etc/ssh/ssh_host_ed25519_key
HostKey /etc/ssh/ssh_host_mldsa44_ed25519_key
KexAlgorithms mlkem768x25519-sha256
Ciphers aes256-gcm@openssh.com
TrustedUserCAKeys /etc/ssh/user_ca.pub
```

## Which field holds what
| Attribute from the issue | Field |
|---|---|
| Key name | `name` |
| UUID of the key | `bom-ref`, unique in the file |
| Private or public | `relatedCryptoMaterialProperties.type` |
| Path | `evidence.occurrences[].location`, with `line` for a file with many keys |
| Format | `format` |
| Description, purpose, user or account | `description`, and `subjectName` for the principals of a certificate |
| Creation date | `creationDate`, not in the example: a key of SSH holds no date. A certificate has `notValidBefore` and `notValidAfter` |
| Hash | `fingerprint` in hex, and `id` in the form that `ssh-keygen` prints |
| Length | `size` |
| Options of a key | `certificateExtensions` in a certificate, `evidence.occurrences[].additionalContext` for `authorized_keys` |
| Environment | `metadata.component`, the system that the CBOM describes |
| Signature algorithm | `relatedCryptographicAssets` of the type `algorithm` |

For four attributes we found no field in 1.7:
- Permissions, first and last discovery stand in `properties` of the private key. The namespace `internal` is for files that stay in your
  organization. For others, register a namespace: https://github.com/CycloneDX/cyclonedx-property-taxonomy.
- Network flows are not in the example.

## Good to know
- The hybrid host key has no `size`. `ssh-keygen` prints 512 for it, the size of its private key in bits
  (https://github.com/openssh/openssh-portable/blob/V_10_7_P2/ssh-mldsa-eddsa.c#L477). The public key has 1344 bytes.
- The algorithm of this key has no `algorithmFamily`: `Composite-ML-DSA` came into the registry after 1.7.2.
- CycloneDX 2.0 gives each algorithm of a protocol a role in `composition` (https://github.com/CycloneDX/specification/pull/1213). In 1.7 they
  are `relatedCryptographicAssets` without a role.
- `known_hosts` is written like `authorized_keys`.
- X.509 is not in the example: OpenSSH 10.7 has no key type for it. `CBOM/Certificate` in
  https://github.com/CycloneDX/bom-examples shows an X.509 certificate.
