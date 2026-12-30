# Traefik 3.8.3

The cryptography in the source of [Traefik](https://github.com/traefik/traefik) 3.8.3, listed with [qnsqy-cbom](https://github.com/quantumsequrity/qnsqy-cbom) 1.2.0 on 30 December 2026.

**[traefik.cbom.json](traefik.cbom.json)** is the list as a CycloneDX 1.7 file. The tables below leave out tests and documentation. The file has these places too, and also 2 public keys and `Unknown (TLS_FALLBACK_SCSV (a signalling value of the registry of TLS cipher suites, not a cipher suite))`, which the tables do not show.

Make it yourself:

```
git clone --depth 1 --branch v3.8.3 https://github.com/traefik/traefik
npx qnsqy-cbom scan traefik --target-name Traefik --target-version 3.8.3 --output traefik.cbom.json
```

## Algorithms

| Algorithm | Where |
|---|---|
| 3DES-168-CBC | [pkg/tls/cipher.go:12](https://github.com/traefik/traefik/blob/c2f95b0c01003af5c1807f2fe7d1ab75948b8de0/pkg/tls/cipher.go#L12)<br>[pkg/tls/cipher.go:22](https://github.com/traefik/traefik/blob/c2f95b0c01003af5c1807f2fe7d1ab75948b8de0/pkg/tls/cipher.go#L22) |
| AES-128-CBC | [pkg/tls/cipher.go:13](https://github.com/traefik/traefik/blob/c2f95b0c01003af5c1807f2fe7d1ab75948b8de0/pkg/tls/cipher.go#L13)<br>[pkg/tls/cipher.go:15](https://github.com/traefik/traefik/blob/c2f95b0c01003af5c1807f2fe7d1ab75948b8de0/pkg/tls/cipher.go#L15)<br>[pkg/tls/cipher.go:19](https://github.com/traefik/traefik/blob/c2f95b0c01003af5c1807f2fe7d1ab75948b8de0/pkg/tls/cipher.go#L19)<br>and 3 more |
| AES-128-GCM | [pkg/tls/cipher.go:16](https://github.com/traefik/traefik/blob/c2f95b0c01003af5c1807f2fe7d1ab75948b8de0/pkg/tls/cipher.go#L16)<br>[pkg/tls/cipher.go:27](https://github.com/traefik/traefik/blob/c2f95b0c01003af5c1807f2fe7d1ab75948b8de0/pkg/tls/cipher.go#L27)<br>[pkg/tls/cipher.go:28](https://github.com/traefik/traefik/blob/c2f95b0c01003af5c1807f2fe7d1ab75948b8de0/pkg/tls/cipher.go#L28)<br>and 1 more |
| AES-256-CBC | [pkg/tls/cipher.go:14](https://github.com/traefik/traefik/blob/c2f95b0c01003af5c1807f2fe7d1ab75948b8de0/pkg/tls/cipher.go#L14)<br>[pkg/tls/cipher.go:20](https://github.com/traefik/traefik/blob/c2f95b0c01003af5c1807f2fe7d1ab75948b8de0/pkg/tls/cipher.go#L20)<br>[pkg/tls/cipher.go:24](https://github.com/traefik/traefik/blob/c2f95b0c01003af5c1807f2fe7d1ab75948b8de0/pkg/tls/cipher.go#L24) |
| AES-256-GCM | [pkg/tls/cipher.go:17](https://github.com/traefik/traefik/blob/c2f95b0c01003af5c1807f2fe7d1ab75948b8de0/pkg/tls/cipher.go#L17)<br>[pkg/tls/cipher.go:29](https://github.com/traefik/traefik/blob/c2f95b0c01003af5c1807f2fe7d1ab75948b8de0/pkg/tls/cipher.go#L29)<br>[pkg/tls/cipher.go:30](https://github.com/traefik/traefik/blob/c2f95b0c01003af5c1807f2fe7d1ab75948b8de0/pkg/tls/cipher.go#L30)<br>and 1 more |
| ChaCha20-Poly1305 | [pkg/tls/cipher.go:31](https://github.com/traefik/traefik/blob/c2f95b0c01003af5c1807f2fe7d1ab75948b8de0/pkg/tls/cipher.go#L31)<br>[pkg/tls/cipher.go:32](https://github.com/traefik/traefik/blob/c2f95b0c01003af5c1807f2fe7d1ab75948b8de0/pkg/tls/cipher.go#L32)<br>[pkg/tls/cipher.go:33](https://github.com/traefik/traefik/blob/c2f95b0c01003af5c1807f2fe7d1ab75948b8de0/pkg/tls/cipher.go#L33)<br>and 2 more |
| ECDHE | [pkg/tls/cipher.go:18](https://github.com/traefik/traefik/blob/c2f95b0c01003af5c1807f2fe7d1ab75948b8de0/pkg/tls/cipher.go#L18)<br>[pkg/tls/cipher.go:19](https://github.com/traefik/traefik/blob/c2f95b0c01003af5c1807f2fe7d1ab75948b8de0/pkg/tls/cipher.go#L19)<br>[pkg/tls/cipher.go:20](https://github.com/traefik/traefik/blob/c2f95b0c01003af5c1807f2fe7d1ab75948b8de0/pkg/tls/cipher.go#L20)<br>and 14 more |
| ECDSA | [pkg/tls/cipher.go:18](https://github.com/traefik/traefik/blob/c2f95b0c01003af5c1807f2fe7d1ab75948b8de0/pkg/tls/cipher.go#L18)<br>[pkg/tls/cipher.go:19](https://github.com/traefik/traefik/blob/c2f95b0c01003af5c1807f2fe7d1ab75948b8de0/pkg/tls/cipher.go#L19)<br>[pkg/tls/cipher.go:20](https://github.com/traefik/traefik/blob/c2f95b0c01003af5c1807f2fe7d1ab75948b8de0/pkg/tls/cipher.go#L20)<br>and 5 more |
| Ed25519 | `webui/src/hooks/use-hub-upgrade-button.tsx!/embedded-der-1`<br>`webui/src/pages/hub-demo/constants.ts!/embedded-der-1`<br>[webui/src/utils/workers/scriptVerificationWorker.ts:38](https://github.com/traefik/traefik/blob/c2f95b0c01003af5c1807f2fe7d1ab75948b8de0/webui/src/utils/workers/scriptVerificationWorker.ts#L38)<br>and 2 more |
| HMAC-SHA-1 | [pkg/tls/cipher.go:11](https://github.com/traefik/traefik/blob/c2f95b0c01003af5c1807f2fe7d1ab75948b8de0/pkg/tls/cipher.go#L11)<br>[pkg/tls/cipher.go:12](https://github.com/traefik/traefik/blob/c2f95b0c01003af5c1807f2fe7d1ab75948b8de0/pkg/tls/cipher.go#L12)<br>[pkg/tls/cipher.go:13](https://github.com/traefik/traefik/blob/c2f95b0c01003af5c1807f2fe7d1ab75948b8de0/pkg/tls/cipher.go#L13)<br>and 8 more |
| HMAC-SHA-256 | [pkg/tls/cipher.go:15](https://github.com/traefik/traefik/blob/c2f95b0c01003af5c1807f2fe7d1ab75948b8de0/pkg/tls/cipher.go#L15)<br>[pkg/tls/cipher.go:25](https://github.com/traefik/traefik/blob/c2f95b0c01003af5c1807f2fe7d1ab75948b8de0/pkg/tls/cipher.go#L25)<br>[pkg/tls/cipher.go:26](https://github.com/traefik/traefik/blob/c2f95b0c01003af5c1807f2fe7d1ab75948b8de0/pkg/tls/cipher.go#L26) |
| RC4-128 | [pkg/tls/cipher.go:11](https://github.com/traefik/traefik/blob/c2f95b0c01003af5c1807f2fe7d1ab75948b8de0/pkg/tls/cipher.go#L11)<br>[pkg/tls/cipher.go:18](https://github.com/traefik/traefik/blob/c2f95b0c01003af5c1807f2fe7d1ab75948b8de0/pkg/tls/cipher.go#L18)<br>[pkg/tls/cipher.go:21](https://github.com/traefik/traefik/blob/c2f95b0c01003af5c1807f2fe7d1ab75948b8de0/pkg/tls/cipher.go#L21) |
| RSA | [pkg/tls/cipher.go:11](https://github.com/traefik/traefik/blob/c2f95b0c01003af5c1807f2fe7d1ab75948b8de0/pkg/tls/cipher.go#L11)<br>[pkg/tls/cipher.go:12](https://github.com/traefik/traefik/blob/c2f95b0c01003af5c1807f2fe7d1ab75948b8de0/pkg/tls/cipher.go#L12)<br>[pkg/tls/cipher.go:13](https://github.com/traefik/traefik/blob/c2f95b0c01003af5c1807f2fe7d1ab75948b8de0/pkg/tls/cipher.go#L13)<br>and 4 more |
| RSA-2048 | [pkg/tls/generate/generate.go:46](https://github.com/traefik/traefik/blob/c2f95b0c01003af5c1807f2fe7d1ab75948b8de0/pkg/tls/generate/generate.go#L46) |
| RSA-4096 | [pkg/provider/acme/account.go:31](https://github.com/traefik/traefik/blob/c2f95b0c01003af5c1807f2fe7d1ab75948b8de0/pkg/provider/acme/account.go#L31) |
| RSA-PKCS1-1.5 | [pkg/tls/cipher.go:11](https://github.com/traefik/traefik/blob/c2f95b0c01003af5c1807f2fe7d1ab75948b8de0/pkg/tls/cipher.go#L11)<br>[pkg/tls/cipher.go:12](https://github.com/traefik/traefik/blob/c2f95b0c01003af5c1807f2fe7d1ab75948b8de0/pkg/tls/cipher.go#L12)<br>[pkg/tls/cipher.go:13](https://github.com/traefik/traefik/blob/c2f95b0c01003af5c1807f2fe7d1ab75948b8de0/pkg/tls/cipher.go#L13)<br>and 13 more |
| SHA-1 | [pkg/provider/kubernetes/crd/kubernetes.go:1468](https://github.com/traefik/traefik/blob/c2f95b0c01003af5c1807f2fe7d1ab75948b8de0/pkg/provider/kubernetes/crd/kubernetes.go#L1468)<br>[pkg/server/cookie/cookie.go:26](https://github.com/traefik/traefik/blob/c2f95b0c01003af5c1807f2fe7d1ab75948b8de0/pkg/server/cookie/cookie.go#L26) |
| SHA-256 | [pkg/api/certificate.go:121](https://github.com/traefik/traefik/blob/c2f95b0c01003af5c1807f2fe7d1ab75948b8de0/pkg/api/certificate.go#L121)<br>[pkg/api/certificate.go:126](https://github.com/traefik/traefik/blob/c2f95b0c01003af5c1807f2fe7d1ab75948b8de0/pkg/api/certificate.go#L126)<br>[pkg/plugins/manager.go:347](https://github.com/traefik/traefik/blob/c2f95b0c01003af5c1807f2fe7d1ab75948b8de0/pkg/plugins/manager.go#L347)<br>and 9 more |
| SHA-512 | [webui/src/utils/workers/scriptVerificationWorker.ts:10](https://github.com/traefik/traefik/blob/c2f95b0c01003af5c1807f2fe7d1ab75948b8de0/webui/src/utils/workers/scriptVerificationWorker.ts#L10) |

## TLS settings

| Protocol | Set in | Where |
|---|---|---|
| TLS | Go program | [pkg/server/service/transport.go:215](https://github.com/traefik/traefik/blob/c2f95b0c01003af5c1807f2fe7d1ab75948b8de0/pkg/server/service/transport.go#L215) |
| TLS | Go program | [pkg/tcp/dialer.go:261](https://github.com/traefik/traefik/blob/c2f95b0c01003af5c1807f2fe7d1ab75948b8de0/pkg/tcp/dialer.go#L261) |
| TLS | Go program | [pkg/tls/cipher.go:10](https://github.com/traefik/traefik/blob/c2f95b0c01003af5c1807f2fe7d1ab75948b8de0/pkg/tls/cipher.go#L10) |
| TLS 1.2 and 1.3 | Go program | [pkg/tls/tlsmanager.go:37](https://github.com/traefik/traefik/blob/c2f95b0c01003af5c1807f2fe7d1ab75948b8de0/pkg/tls/tlsmanager.go#L37) |

## Libraries of cryptography

| Library | Version | Where |
|---|---|---|
| @noble/ed25519 | 3.2.0 | [webui/package.json:34](https://github.com/traefik/traefik/blob/c2f95b0c01003af5c1807f2fe7d1ab75948b8de0/webui/package.json#L34)<br>[webui/yarn.lock:619](https://github.com/traefik/traefik/blob/c2f95b0c01003af5c1807f2fe7d1ab75948b8de0/webui/yarn.lock#L619) |
| @noble/hashes | 2.4.0 | [webui/package.json:35](https://github.com/traefik/traefik/blob/c2f95b0c01003af5c1807f2fe7d1ab75948b8de0/webui/package.json#L35)<br>[webui/yarn.lock:626](https://github.com/traefik/traefik/blob/c2f95b0c01003af5c1807f2fe7d1ab75948b8de0/webui/yarn.lock#L626) |
| github.com/go-jose/go-jose | v4.1.9 | [go.mod:221](https://github.com/traefik/traefik/blob/c2f95b0c01003af5c1807f2fe7d1ab75948b8de0/go.mod#L221) |
| github.com/golang-jwt/jwt | v4.5.2 | [go.mod:252](https://github.com/traefik/traefik/blob/c2f95b0c01003af5c1807f2fe7d1ab75948b8de0/go.mod#L252) |
| github.com/golang-jwt/jwt | v5.3.1 | [go.mod:253](https://github.com/traefik/traefik/blob/c2f95b0c01003af5c1807f2fe7d1ab75948b8de0/go.mod#L253) |
| github.com/quic-go/quic-go | v0.66.0 | [go.mod:62](https://github.com/traefik/traefik/blob/c2f95b0c01003af5c1807f2fe7d1ab75948b8de0/go.mod#L62) |
| github.com/tjfoc/gmsm | v1.4.1 | [go.mod:368](https://github.com/traefik/traefik/blob/c2f95b0c01003af5c1807f2fe7d1ab75948b8de0/go.mod#L368) |
| github.com/youmark/pkcs8 | v0.0.0-20240726163527-a2c0da244d78 | [go.mod:382](https://github.com/traefik/traefik/blob/c2f95b0c01003af5c1807f2fe7d1ab75948b8de0/go.mod#L382) |
| golang.org/x/crypto | v0.61.0 | [go.mod:106](https://github.com/traefik/traefik/blob/c2f95b0c01003af5c1807f2fe7d1ab75948b8de0/go.mod#L106) |
| software.sslmate.com/src/go-pkcs12 | v0.7.4 | [go.mod:421](https://github.com/traefik/traefik/blob/c2f95b0c01003af5c1807f2fe7d1ab75948b8de0/go.mod#L421) |

See [about these files](../../../README.md#about-these-files).
