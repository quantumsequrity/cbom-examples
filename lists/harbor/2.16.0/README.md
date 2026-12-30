# Harbor 2.16.0

The cryptography in the source of [Harbor](https://github.com/goharbor/harbor) 2.16.0, listed with [qnsqy-cbom](https://github.com/quantumsequrity/qnsqy-cbom) 1.2.0 on 30 December 2026.

**[harbor.cbom.json](harbor.cbom.json)** is the list as a CycloneDX 1.7 file. The tables below leave out tests. The file has these places too, and also 2 certificates and 2 public keys, which the tables do not show.

Make it yourself:

```
git clone --depth 1 --branch v2.16.0 https://github.com/goharbor/harbor
npx qnsqy-cbom scan harbor --target-name Harbor --target-version 2.16.0 --output harbor.cbom.json
```

## Algorithms

| Algorithm | Where |
|---|---|
| AES | [src/common/utils/encrypt.go:101](https://github.com/goharbor/harbor/blob/e69b1bfab9c945cdbddf74d04d19200011108af0/src/common/utils/encrypt.go#L101)<br>[src/common/utils/encrypt.go:144](https://github.com/goharbor/harbor/blob/e69b1bfab9c945cdbddf74d04d19200011108af0/src/common/utils/encrypt.go#L144) |
| AES-128-GCM | [src/common/http/tls.go:77](https://github.com/goharbor/harbor/blob/e69b1bfab9c945cdbddf74d04d19200011108af0/src/common/http/tls.go#L77)<br>[src/common/http/tls.go:78](https://github.com/goharbor/harbor/blob/e69b1bfab9c945cdbddf74d04d19200011108af0/src/common/http/tls.go#L78) |
| AES-256-GCM | [src/common/http/tls.go:73](https://github.com/goharbor/harbor/blob/e69b1bfab9c945cdbddf74d04d19200011108af0/src/common/http/tls.go#L73)<br>[src/common/http/tls.go:75](https://github.com/goharbor/harbor/blob/e69b1bfab9c945cdbddf74d04d19200011108af0/src/common/http/tls.go#L75) |
| AES-CFB | [src/common/utils/encrypt.go:117](https://github.com/goharbor/harbor/blob/e69b1bfab9c945cdbddf74d04d19200011108af0/src/common/utils/encrypt.go#L117)<br>[src/common/utils/encrypt.go:157](https://github.com/goharbor/harbor/blob/e69b1bfab9c945cdbddf74d04d19200011108af0/src/common/utils/encrypt.go#L157) |
| ChaCha20-Poly1305 | [src/common/http/tls.go:74](https://github.com/goharbor/harbor/blob/e69b1bfab9c945cdbddf74d04d19200011108af0/src/common/http/tls.go#L74)<br>[src/common/http/tls.go:76](https://github.com/goharbor/harbor/blob/e69b1bfab9c945cdbddf74d04d19200011108af0/src/common/http/tls.go#L76) |
| ECDHE | [src/common/http/tls.go:73](https://github.com/goharbor/harbor/blob/e69b1bfab9c945cdbddf74d04d19200011108af0/src/common/http/tls.go#L73)<br>[src/common/http/tls.go:74](https://github.com/goharbor/harbor/blob/e69b1bfab9c945cdbddf74d04d19200011108af0/src/common/http/tls.go#L74)<br>[src/common/http/tls.go:75](https://github.com/goharbor/harbor/blob/e69b1bfab9c945cdbddf74d04d19200011108af0/src/common/http/tls.go#L75)<br>and 3 more |
| ECDHE-P-256 | [src/common/http/tls.go:68](https://github.com/goharbor/harbor/blob/e69b1bfab9c945cdbddf74d04d19200011108af0/src/common/http/tls.go#L68) |
| ECDSA | [src/common/http/tls.go:73](https://github.com/goharbor/harbor/blob/e69b1bfab9c945cdbddf74d04d19200011108af0/src/common/http/tls.go#L73)<br>[src/common/http/tls.go:74](https://github.com/goharbor/harbor/blob/e69b1bfab9c945cdbddf74d04d19200011108af0/src/common/http/tls.go#L74)<br>[src/common/http/tls.go:77](https://github.com/goharbor/harbor/blob/e69b1bfab9c945cdbddf74d04d19200011108af0/src/common/http/tls.go#L77) |
| MD5 | [tools/release/release_utils.sh:12](https://github.com/goharbor/harbor/blob/e69b1bfab9c945cdbddf74d04d19200011108af0/tools/release/release_utils.sh#L12)<br>[tools/release/release_utils.sh:14](https://github.com/goharbor/harbor/blob/e69b1bfab9c945cdbddf74d04d19200011108af0/tools/release/release_utils.sh#L14) |
| PBKDF2 | [src/common/utils/encrypt.go:91](https://github.com/goharbor/harbor/blob/e69b1bfab9c945cdbddf74d04d19200011108af0/src/common/utils/encrypt.go#L91) |
| RSA-4096 | [src/jobservice/ca.crt:1](https://github.com/goharbor/harbor/blob/e69b1bfab9c945cdbddf74d04d19200011108af0/src/jobservice/ca.crt#L1)<br>[src/jobservice/server.crt:1](https://github.com/goharbor/harbor/blob/e69b1bfab9c945cdbddf74d04d19200011108af0/src/jobservice/server.crt#L1)<br>[make/photon/prepare/scripts/gencert.sh:17](https://github.com/goharbor/harbor/blob/e69b1bfab9c945cdbddf74d04d19200011108af0/make/photon/prepare/scripts/gencert.sh#L17)<br>and 10 more |
| RSA-PKCS1-1.5 | [src/common/http/tls.go:75](https://github.com/goharbor/harbor/blob/e69b1bfab9c945cdbddf74d04d19200011108af0/src/common/http/tls.go#L75)<br>[src/common/http/tls.go:76](https://github.com/goharbor/harbor/blob/e69b1bfab9c945cdbddf74d04d19200011108af0/src/common/http/tls.go#L76)<br>[src/common/http/tls.go:78](https://github.com/goharbor/harbor/blob/e69b1bfab9c945cdbddf74d04d19200011108af0/src/common/http/tls.go#L78)<br>and 2 more |
| RSA-PKCS1-1.5-SHA-1 | [src/jobservice/server.crt:1](https://github.com/goharbor/harbor/blob/e69b1bfab9c945cdbddf74d04d19200011108af0/src/jobservice/server.crt#L1) |
| RSA-PKCS1-1.5-SHA-256-4096 | [src/jobservice/ca.crt:1](https://github.com/goharbor/harbor/blob/e69b1bfab9c945cdbddf74d04d19200011108af0/src/jobservice/ca.crt#L1) |
| RSA-PSS | [src/pkg/token/options.go:48](https://github.com/goharbor/harbor/blob/e69b1bfab9c945cdbddf74d04d19200011108af0/src/pkg/token/options.go#L48)<br>[src/pkg/token/options.go:89](https://github.com/goharbor/harbor/blob/e69b1bfab9c945cdbddf74d04d19200011108af0/src/pkg/token/options.go#L89) |
| SHA-1 | [src/common/utils/encrypt.go:64](https://github.com/goharbor/harbor/blob/e69b1bfab9c945cdbddf74d04d19200011108af0/src/common/utils/encrypt.go#L64) |
| SHA-256 | [make/photon/prepare/scripts/gencert.sh:25](https://github.com/goharbor/harbor/blob/e69b1bfab9c945cdbddf74d04d19200011108af0/make/photon/prepare/scripts/gencert.sh#L25)<br>[make/photon/prepare/scripts/gencert.sh:32](https://github.com/goharbor/harbor/blob/e69b1bfab9c945cdbddf74d04d19200011108af0/make/photon/prepare/scripts/gencert.sh#L32)<br>[make/photon/prepare/scripts/gencert.sh:35](https://github.com/goharbor/harbor/blob/e69b1bfab9c945cdbddf74d04d19200011108af0/make/photon/prepare/scripts/gencert.sh#L35)<br>and 20 more |
| x25519 | [src/common/http/tls.go:69](https://github.com/goharbor/harbor/blob/e69b1bfab9c945cdbddf74d04d19200011108af0/src/common/http/tls.go#L69) |

## Chosen at run time

The list has the place of each of these calls. Most often the algorithm comes from a variable, a setting or a key. In the file they stand under "Unknown (chosen at run time)".

| Call | Where |
|---|---|
| `jwt.GetSigningMethod` | [src/pkg/token/options.go:84](https://github.com/goharbor/harbor/blob/e69b1bfab9c945cdbddf74d04d19200011108af0/src/pkg/token/options.go#L84) |
| `jwt.NewWithClaims` | [src/pkg/token/token.go:42](https://github.com/goharbor/harbor/blob/e69b1bfab9c945cdbddf74d04d19200011108af0/src/pkg/token/token.go#L42) |
| `jwt.WithValidMethods` | [src/pkg/token/token.go:68](https://github.com/goharbor/harbor/blob/e69b1bfab9c945cdbddf74d04d19200011108af0/src/pkg/token/token.go#L68) |

## TLS settings

| Protocol | Set in | Where |
|---|---|---|
| TLS 1.2 and 1.3 | Go program | [src/common/http/tls.go:67](https://github.com/goharbor/harbor/blob/e69b1bfab9c945cdbddf74d04d19200011108af0/src/common/http/tls.go#L67) |
| TLS 1.2 and 1.3 | Go program | [src/lib/cache/redis/util.go:72](https://github.com/goharbor/harbor/blob/e69b1bfab9c945cdbddf74d04d19200011108af0/src/lib/cache/redis/util.go#L72) |
| TLS 1.2 and 1.3 | Go program | [src/pkg/oidc/helper.go:112](https://github.com/goharbor/harbor/blob/e69b1bfab9c945cdbddf74d04d19200011108af0/src/pkg/oidc/helper.go#L112) |
| TLS 1.2 and 1.3 | nginx | [make/photon/prepare/templates/nginx/nginx.https.conf.jinja:73](https://github.com/goharbor/harbor/blob/e69b1bfab9c945cdbddf74d04d19200011108af0/make/photon/prepare/templates/nginx/nginx.https.conf.jinja#L73) |
| TLS 1.2 and 1.3 | nginx | [make/photon/prepare/templates/portal/nginx.conf.jinja:30](https://github.com/goharbor/harbor/blob/e69b1bfab9c945cdbddf74d04d19200011108af0/make/photon/prepare/templates/portal/nginx.conf.jinja#L30) |

## Libraries of cryptography

| Library | Version | Where |
|---|---|---|
| @noble/hashes | 1.4.0 | [src/portal/app-swagger-ui/package-lock.json:539](https://github.com/goharbor/harbor/blob/e69b1bfab9c945cdbddf74d04d19200011108af0/src/portal/app-swagger-ui/package-lock.json#L539)<br>[src/portal/package-lock.json:5788](https://github.com/goharbor/harbor/blob/e69b1bfab9c945cdbddf74d04d19200011108af0/src/portal/package-lock.json#L5788) |
| @peculiar/x509 | 1.14.3 | [src/portal/app-swagger-ui/package-lock.json:698](https://github.com/goharbor/harbor/blob/e69b1bfab9c945cdbddf74d04d19200011108af0/src/portal/app-swagger-ui/package-lock.json#L698)<br>[src/portal/package-lock.json:6541](https://github.com/goharbor/harbor/blob/e69b1bfab9c945cdbddf74d04d19200011108af0/src/portal/package-lock.json#L6541) |
| github.com/go-jose/go-jose | v4.1.6 | [src/go.mod:129](https://github.com/goharbor/harbor/blob/e69b1bfab9c945cdbddf74d04d19200011108af0/src/go.mod#L129) |
| github.com/golang-jwt/jwt | v4.5.2 | [src/go.mod:146](https://github.com/goharbor/harbor/blob/e69b1bfab9c945cdbddf74d04d19200011108af0/src/go.mod#L146) |
| github.com/golang-jwt/jwt | v5.3.1 | [src/go.mod:32](https://github.com/goharbor/harbor/blob/e69b1bfab9c945cdbddf74d04d19200011108af0/src/go.mod#L32) |
| golang.org/x/crypto | v0.57.0 | [src/go.mod:66](https://github.com/goharbor/harbor/blob/e69b1bfab9c945cdbddf74d04d19200011108af0/src/go.mod#L66) |
| http-signature | 1.4.0 | [src/portal/package-lock.json:12567](https://github.com/goharbor/harbor/blob/e69b1bfab9c945cdbddf74d04d19200011108af0/src/portal/package-lock.json#L12567) |
| jose | 6.2.8 | [src/portal/package-lock.json:13257](https://github.com/goharbor/harbor/blob/e69b1bfab9c945cdbddf74d04d19200011108af0/src/portal/package-lock.json#L13257) |
| pkijs | 3.4.0 | [src/portal/app-swagger-ui/package-lock.json:5072](https://github.com/goharbor/harbor/blob/e69b1bfab9c945cdbddf74d04d19200011108af0/src/portal/app-swagger-ui/package-lock.json#L5072)<br>[src/portal/package-lock.json:15923](https://github.com/goharbor/harbor/blob/e69b1bfab9c945cdbddf74d04d19200011108af0/src/portal/package-lock.json#L15923) |
| selfsigned | 5.5.0 | [src/portal/app-swagger-ui/package-lock.json:5813](https://github.com/goharbor/harbor/blob/e69b1bfab9c945cdbddf74d04d19200011108af0/src/portal/app-swagger-ui/package-lock.json#L5813)<br>[src/portal/package-lock.json:17106](https://github.com/goharbor/harbor/blob/e69b1bfab9c945cdbddf74d04d19200011108af0/src/portal/package-lock.json#L17106) |
| sha.js | 2.4.12 | [src/portal/app-swagger-ui/package-lock.json:6039](https://github.com/goharbor/harbor/blob/e69b1bfab9c945cdbddf74d04d19200011108af0/src/portal/app-swagger-ui/package-lock.json#L6039) |
| sshpk | 1.18.0 | [src/portal/package-lock.json:17778](https://github.com/goharbor/harbor/blob/e69b1bfab9c945cdbddf74d04d19200011108af0/src/portal/package-lock.json#L17778) |
| tweetnacl | 0.14.5 | [src/portal/package-lock.json:18764](https://github.com/goharbor/harbor/blob/e69b1bfab9c945cdbddf74d04d19200011108af0/src/portal/package-lock.json#L18764) |

See [about these files](../../../README.md#about-these-files).
