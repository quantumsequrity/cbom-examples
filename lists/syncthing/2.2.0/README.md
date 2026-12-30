# Syncthing 2.2.0

The cryptography in the source of [Syncthing](https://github.com/syncthing/syncthing) 2.2.0, listed with [qnsqy-cbom](https://github.com/quantumsequrity/qnsqy-cbom) 1.2.0 on 30 December 2026.

**[syncthing.cbom.json](syncthing.cbom.json)** is the list as a CycloneDX 1.7 file. The tables below leave out tests, documentation and the folder `.github`. The file has these places too, and also 1 public key and `Unknown (PEM block EC PUBLIC KEY not read)`, which the tables do not show.

Make it yourself:

```
git clone --depth 1 --branch v2.2.0 https://github.com/syncthing/syncthing
npx qnsqy-cbom scan syncthing --target-name Syncthing --target-version 2.2.0 --output syncthing.cbom.json
```

## Algorithms

| Algorithm | Where |
|---|---|
| 3DES-168-CBC | [cmd/infra/strelaypoolsrv/main.go:218](https://github.com/syncthing/syncthing/blob/4c7658921531133bfcb7f73679bf4263555d5332/cmd/infra/strelaypoolsrv/main.go#L218)<br>[cmd/infra/strelaypoolsrv/main.go:219](https://github.com/syncthing/syncthing/blob/4c7658921531133bfcb7f73679bf4263555d5332/cmd/infra/strelaypoolsrv/main.go#L219) |
| AES-128-CBC | [cmd/infra/strelaypoolsrv/main.go:212](https://github.com/syncthing/syncthing/blob/4c7658921531133bfcb7f73679bf4263555d5332/cmd/infra/strelaypoolsrv/main.go#L212)<br>[cmd/infra/strelaypoolsrv/main.go:213](https://github.com/syncthing/syncthing/blob/4c7658921531133bfcb7f73679bf4263555d5332/cmd/infra/strelaypoolsrv/main.go#L213)<br>[cmd/infra/strelaypoolsrv/main.go:216](https://github.com/syncthing/syncthing/blob/4c7658921531133bfcb7f73679bf4263555d5332/cmd/infra/strelaypoolsrv/main.go#L216)<br>and 10 more |
| AES-128-GCM | [cmd/infra/strelaypoolsrv/main.go:210](https://github.com/syncthing/syncthing/blob/4c7658921531133bfcb7f73679bf4263555d5332/cmd/infra/strelaypoolsrv/main.go#L210)<br>[cmd/infra/strelaypoolsrv/main.go:211](https://github.com/syncthing/syncthing/blob/4c7658921531133bfcb7f73679bf4263555d5332/cmd/infra/strelaypoolsrv/main.go#L211)<br>[cmd/strelaysrv/main.go:181](https://github.com/syncthing/syncthing/blob/4c7658921531133bfcb7f73679bf4263555d5332/cmd/strelaysrv/main.go#L181)<br>and 6 more |
| AES-256-CBC | [cmd/infra/strelaypoolsrv/main.go:214](https://github.com/syncthing/syncthing/blob/4c7658921531133bfcb7f73679bf4263555d5332/cmd/infra/strelaypoolsrv/main.go#L214)<br>[cmd/infra/strelaypoolsrv/main.go:215](https://github.com/syncthing/syncthing/blob/4c7658921531133bfcb7f73679bf4263555d5332/cmd/infra/strelaypoolsrv/main.go#L215)<br>[cmd/infra/strelaypoolsrv/main.go:217](https://github.com/syncthing/syncthing/blob/4c7658921531133bfcb7f73679bf4263555d5332/cmd/infra/strelaypoolsrv/main.go#L217)<br>and 7 more |
| AES-256-GCM | [lib/tlsutil/tlsutil.go:55](https://github.com/syncthing/syncthing/blob/4c7658921531133bfcb7f73679bf4263555d5332/lib/tlsutil/tlsutil.go#L55)<br>[lib/tlsutil/tlsutil.go:56](https://github.com/syncthing/syncthing/blob/4c7658921531133bfcb7f73679bf4263555d5332/lib/tlsutil/tlsutil.go#L56)<br>[lib/tlsutil/tlsutil.go:68](https://github.com/syncthing/syncthing/blob/4c7658921531133bfcb7f73679bf4263555d5332/lib/tlsutil/tlsutil.go#L68) |
| bcrypt | [lib/config/guiconfiguration.go:147](https://github.com/syncthing/syncthing/blob/4c7658921531133bfcb7f73679bf4263555d5332/lib/config/guiconfiguration.go#L147)<br>[lib/config/guiconfiguration.go:159](https://github.com/syncthing/syncthing/blob/4c7658921531133bfcb7f73679bf4263555d5332/lib/config/guiconfiguration.go#L159) |
| ChaCha20-Poly1305 | [lib/tlsutil/tlsutil.go:48](https://github.com/syncthing/syncthing/blob/4c7658921531133bfcb7f73679bf4263555d5332/lib/tlsutil/tlsutil.go#L48)<br>[lib/tlsutil/tlsutil.go:49](https://github.com/syncthing/syncthing/blob/4c7658921531133bfcb7f73679bf4263555d5332/lib/tlsutil/tlsutil.go#L49) |
| EC-P-521 | `lib/upgrade/signingkey.pem!/embedded-der-1` |
| ECDHE | [cmd/infra/strelaypoolsrv/main.go:210](https://github.com/syncthing/syncthing/blob/4c7658921531133bfcb7f73679bf4263555d5332/cmd/infra/strelaypoolsrv/main.go#L210)<br>[cmd/infra/strelaypoolsrv/main.go:211](https://github.com/syncthing/syncthing/blob/4c7658921531133bfcb7f73679bf4263555d5332/cmd/infra/strelaypoolsrv/main.go#L211)<br>[cmd/infra/strelaypoolsrv/main.go:212](https://github.com/syncthing/syncthing/blob/4c7658921531133bfcb7f73679bf4263555d5332/cmd/infra/strelaypoolsrv/main.go#L212)<br>and 28 more |
| ECDSA | [cmd/infra/strelaypoolsrv/main.go:211](https://github.com/syncthing/syncthing/blob/4c7658921531133bfcb7f73679bf4263555d5332/cmd/infra/strelaypoolsrv/main.go#L211)<br>[cmd/infra/strelaypoolsrv/main.go:213](https://github.com/syncthing/syncthing/blob/4c7658921531133bfcb7f73679bf4263555d5332/cmd/infra/strelaypoolsrv/main.go#L213)<br>[cmd/infra/strelaypoolsrv/main.go:215](https://github.com/syncthing/syncthing/blob/4c7658921531133bfcb7f73679bf4263555d5332/cmd/infra/strelaypoolsrv/main.go#L215)<br>and 14 more |
| ECDSA-P-256 | [lib/tlsutil/tlsutil.go:119](https://github.com/syncthing/syncthing/blob/4c7658921531133bfcb7f73679bf4263555d5332/lib/tlsutil/tlsutil.go#L119) |
| ECDSA-P-384 | [cmd/dev/stvanity/main.go:90](https://github.com/syncthing/syncthing/blob/4c7658921531133bfcb7f73679bf4263555d5332/cmd/dev/stvanity/main.go#L90) |
| ECDSA-P-521 | [lib/signature/signature.go:30](https://github.com/syncthing/syncthing/blob/4c7658921531133bfcb7f73679bf4263555d5332/lib/signature/signature.go#L30) |
| Ed25519 | [lib/tlsutil/tlsutil.go:127](https://github.com/syncthing/syncthing/blob/4c7658921531133bfcb7f73679bf4263555d5332/lib/tlsutil/tlsutil.go#L127) |
| HKDF-SHA-256 | [lib/protocol/encryption.go:598](https://github.com/syncthing/syncthing/blob/4c7658921531133bfcb7f73679bf4263555d5332/lib/protocol/encryption.go#L598) |
| HMAC-SHA-1 | [cmd/infra/strelaypoolsrv/main.go:212](https://github.com/syncthing/syncthing/blob/4c7658921531133bfcb7f73679bf4263555d5332/cmd/infra/strelaypoolsrv/main.go#L212)<br>[cmd/infra/strelaypoolsrv/main.go:213](https://github.com/syncthing/syncthing/blob/4c7658921531133bfcb7f73679bf4263555d5332/cmd/infra/strelaypoolsrv/main.go#L213)<br>[cmd/infra/strelaypoolsrv/main.go:214](https://github.com/syncthing/syncthing/blob/4c7658921531133bfcb7f73679bf4263555d5332/cmd/infra/strelaypoolsrv/main.go#L214)<br>and 19 more |
| HMAC-SHA-256 | [lib/tlsutil/tlsutil.go:61](https://github.com/syncthing/syncthing/blob/4c7658921531133bfcb7f73679bf4263555d5332/lib/tlsutil/tlsutil.go#L61)<br>[lib/tlsutil/tlsutil.go:63](https://github.com/syncthing/syncthing/blob/4c7658921531133bfcb7f73679bf4263555d5332/lib/tlsutil/tlsutil.go#L63)<br>[lib/tlsutil/tlsutil.go:69](https://github.com/syncthing/syncthing/blob/4c7658921531133bfcb7f73679bf4263555d5332/lib/tlsutil/tlsutil.go#L69) |
| RSA | [cmd/infra/strelaypoolsrv/main.go:216](https://github.com/syncthing/syncthing/blob/4c7658921531133bfcb7f73679bf4263555d5332/cmd/infra/strelaypoolsrv/main.go#L216)<br>[cmd/infra/strelaypoolsrv/main.go:217](https://github.com/syncthing/syncthing/blob/4c7658921531133bfcb7f73679bf4263555d5332/cmd/infra/strelaypoolsrv/main.go#L217)<br>[cmd/infra/strelaypoolsrv/main.go:219](https://github.com/syncthing/syncthing/blob/4c7658921531133bfcb7f73679bf4263555d5332/cmd/infra/strelaypoolsrv/main.go#L219)<br>and 5 more |
| RSA-PKCS1-1.5 | [cmd/infra/strelaypoolsrv/main.go:216](https://github.com/syncthing/syncthing/blob/4c7658921531133bfcb7f73679bf4263555d5332/cmd/infra/strelaypoolsrv/main.go#L216)<br>[cmd/infra/strelaypoolsrv/main.go:217](https://github.com/syncthing/syncthing/blob/4c7658921531133bfcb7f73679bf4263555d5332/cmd/infra/strelaypoolsrv/main.go#L217)<br>[cmd/infra/strelaypoolsrv/main.go:219](https://github.com/syncthing/syncthing/blob/4c7658921531133bfcb7f73679bf4263555d5332/cmd/infra/strelaypoolsrv/main.go#L219)<br>and 21 more |
| scrypt | [lib/protocol/encryption.go:571](https://github.com/syncthing/syncthing/blob/4c7658921531133bfcb7f73679bf4263555d5332/lib/protocol/encryption.go#L571) |
| SHA-256 | [cmd/dev/stcompdirs/main.go:109](https://github.com/syncthing/syncthing/blob/4c7658921531133bfcb7f73679bf4263555d5332/cmd/dev/stcompdirs/main.go#L109)<br>[cmd/dev/stcompdirs/main.go:156](https://github.com/syncthing/syncthing/blob/4c7658921531133bfcb7f73679bf4263555d5332/cmd/dev/stcompdirs/main.go#L156)<br>[cmd/dev/stwatchfile/main.go:90](https://github.com/syncthing/syncthing/blob/4c7658921531133bfcb7f73679bf4263555d5332/cmd/dev/stwatchfile/main.go#L90)<br>and 13 more |
| XChaCha20-Poly1305 | [lib/protocol/encryption.go:479](https://github.com/syncthing/syncthing/blob/4c7658921531133bfcb7f73679bf4263555d5332/lib/protocol/encryption.go#L479)<br>[lib/protocol/encryption.go:503](https://github.com/syncthing/syncthing/blob/4c7658921531133bfcb7f73679bf4263555d5332/lib/protocol/encryption.go#L503) |

## TLS settings

| Protocol | Set in | Where |
|---|---|---|
| TLS | Go program | [lib/tlsutil/tlsutil.go:46](https://github.com/syncthing/syncthing/blob/4c7658921531133bfcb7f73679bf4263555d5332/lib/tlsutil/tlsutil.go#L46) |
| TLS 1.0, 1.1, 1.2 and 1.3 | Go program | [cmd/infra/strelaypoolsrv/main.go:206](https://github.com/syncthing/syncthing/blob/4c7658921531133bfcb7f73679bf4263555d5332/cmd/infra/strelaypoolsrv/main.go#L206) |
| TLS 1.2 and 1.3 | Go program | [cmd/stdiscosrv/apisrv.go:106](https://github.com/syncthing/syncthing/blob/4c7658921531133bfcb7f73679bf4263555d5332/cmd/stdiscosrv/apisrv.go#L106)<br>[cmd/strelaysrv/main.go:179](https://github.com/syncthing/syncthing/blob/4c7658921531133bfcb7f73679bf4263555d5332/cmd/strelaysrv/main.go#L179)<br>[lib/discover/global.go:129](https://github.com/syncthing/syncthing/blob/4c7658921531133bfcb7f73679bf4263555d5332/lib/discover/global.go#L129)<br>and 3 more |
| TLS 1.3 | Go program | [lib/tlsutil/tlsutil.go:80](https://github.com/syncthing/syncthing/blob/4c7658921531133bfcb7f73679bf4263555d5332/lib/tlsutil/tlsutil.go#L80) |

## Libraries of cryptography

| Library | Version | Where |
|---|---|---|
| github.com/quic-go/quic-go | v0.65.0 | [go.mod:37](https://github.com/syncthing/syncthing/blob/4c7658921531133bfcb7f73679bf4263555d5332/go.mod#L37) |
| golang.org/x/crypto | v0.59.0 | [go.mod:48](https://github.com/syncthing/syncthing/blob/4c7658921531133bfcb7f73679bf4263555d5332/go.mod#L48) |

See [about these files](../../../README.md#about-these-files).
