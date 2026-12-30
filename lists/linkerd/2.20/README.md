# Linkerd 2.20

The cryptography in the source of [Linkerd](https://github.com/linkerd/linkerd2) 2.20, listed with [qnsqy-cbom](https://github.com/quantumsequrity/qnsqy-cbom) 1.2.0 on 30 December 2026.

**[linkerd.cbom.json](linkerd.cbom.json)** is the list as a CycloneDX 1.7 file. The tables below leave out tests. The file has these places, too.

Make it yourself:

```
git clone --depth 1 --branch version-2.20 https://github.com/linkerd/linkerd2
npx qnsqy-cbom scan linkerd2 --target-name Linkerd --target-version 2.20 --output linkerd.cbom.json
```

## Algorithms

| Algorithm | Where |
|---|---|
| EC-P-256 | [bin/certs-openssl:22](https://github.com/linkerd/linkerd2/blob/eadc1acf79ad2e766afbdceadb77f1594296fd77/bin/certs-openssl#L22)<br>[bin/certs-openssl:28](https://github.com/linkerd/linkerd2/blob/eadc1acf79ad2e766afbdceadb77f1594296fd77/bin/certs-openssl#L28) |
| ECDSA-P-256 | [pkg/tls/ca.go:146](https://github.com/linkerd/linkerd2/blob/eadc1acf79ad2e766afbdceadb77f1594296fd77/pkg/tls/ca.go#L146) |
| ECDSA-SHA-256 | [pkg/tls/ca.go:261](https://github.com/linkerd/linkerd2/blob/eadc1acf79ad2e766afbdceadb77f1594296fd77/pkg/tls/ca.go#L261) |
| SHA-256 | [bin/certs-openssl:25](https://github.com/linkerd/linkerd2/blob/eadc1acf79ad2e766afbdceadb77f1594296fd77/bin/certs-openssl#L25)<br>[bin/certs-openssl:31](https://github.com/linkerd/linkerd2/blob/eadc1acf79ad2e766afbdceadb77f1594296fd77/bin/certs-openssl#L31)<br>[bin/certs-openssl:32](https://github.com/linkerd/linkerd2/blob/eadc1acf79ad2e766afbdceadb77f1594296fd77/bin/certs-openssl#L32)<br>and 5 more |

## TLS settings

| Protocol | Set in | Where |
|---|---|---|
| TLS 1.2 and 1.3 | shell script | [bin/scurl:3](https://github.com/linkerd/linkerd2/blob/eadc1acf79ad2e766afbdceadb77f1594296fd77/bin/scurl#L3) |
| TLS 1.3 | Go program | [controller/webhook/server.go:68](https://github.com/linkerd/linkerd2/blob/eadc1acf79ad2e766afbdceadb77f1594296fd77/controller/webhook/server.go#L68) |
| TLS 1.3 | Go program | [viz/tap/api/server.go:79](https://github.com/linkerd/linkerd2/blob/eadc1acf79ad2e766afbdceadb77f1594296fd77/viz/tap/api/server.go#L79) |

## Libraries of cryptography

| Library | Version | Where |
|---|---|---|
| @noble/hashes | 1.4.0 | [web/app/yarn.lock:1845](https://github.com/linkerd/linkerd2/blob/eadc1acf79ad2e766afbdceadb77f1594296fd77/web/app/yarn.lock#L1845) |
| @peculiar/x509 | 1.14.3 | [web/app/yarn.lock:1977](https://github.com/linkerd/linkerd2/blob/eadc1acf79ad2e766afbdceadb77f1594296fd77/web/app/yarn.lock#L1977) |
| aws-lc-rs | 1.17.0 | [Cargo.lock:113](https://github.com/linkerd/linkerd2/blob/eadc1acf79ad2e766afbdceadb77f1594296fd77/Cargo.lock#L113) |
| aws-lc-sys | 0.41.0 | [Cargo.lock:123](https://github.com/linkerd/linkerd2/blob/eadc1acf79ad2e766afbdceadb77f1594296fd77/Cargo.lock#L123) |
| chacha20 | 0.10.0 | [Cargo.lock:240](https://github.com/linkerd/linkerd2/blob/eadc1acf79ad2e766afbdceadb77f1594296fd77/Cargo.lock#L240) |
| github.com/golang-jwt/jwt | v5.3.1 | [go.mod:58](https://github.com/linkerd/linkerd2/blob/eadc1acf79ad2e766afbdceadb77f1594296fd77/go.mod#L58) |
| golang.org/x/crypto | v0.53.0 | [go.mod:144](https://github.com/linkerd/linkerd2/blob/eadc1acf79ad2e766afbdceadb77f1594296fd77/go.mod#L144) |
| node-forge | 1.4.0 | [web/app/yarn.lock:7556](https://github.com/linkerd/linkerd2/blob/eadc1acf79ad2e766afbdceadb77f1594296fd77/web/app/yarn.lock#L7556) |
| openssl-sys | 0.9.117 | [Cargo.lock:1660](https://github.com/linkerd/linkerd2/blob/eadc1acf79ad2e766afbdceadb77f1594296fd77/Cargo.lock#L1660) |
| pkijs | 3.3.3 | [web/app/yarn.lock:8050](https://github.com/linkerd/linkerd2/blob/eadc1acf79ad2e766afbdceadb77f1594296fd77/web/app/yarn.lock#L8050) |
| ring | 0.17.14 | [Cargo.lock:2011](https://github.com/linkerd/linkerd2/blob/eadc1acf79ad2e766afbdceadb77f1594296fd77/Cargo.lock#L2011) |
| rust-openssl | 0.10.81 | [Cargo.lock:1629](https://github.com/linkerd/linkerd2/blob/eadc1acf79ad2e766afbdceadb77f1594296fd77/Cargo.lock#L1629) |
| rustls | 0.23.40 | [Cargo.lock:2047](https://github.com/linkerd/linkerd2/blob/eadc1acf79ad2e766afbdceadb77f1594296fd77/Cargo.lock#L2047) |
| rustls-webpki | 0.103.13 | [Cargo.lock:2106](https://github.com/linkerd/linkerd2/blob/eadc1acf79ad2e766afbdceadb77f1594296fd77/Cargo.lock#L2106) |
| schannel | 0.1.29 | [Cargo.lock:2124](https://github.com/linkerd/linkerd2/blob/eadc1acf79ad2e766afbdceadb77f1594296fd77/Cargo.lock#L2124) |
| security-framework | 2.11.1 | [Cargo.lock:2172](https://github.com/linkerd/linkerd2/blob/eadc1acf79ad2e766afbdceadb77f1594296fd77/Cargo.lock#L2172) |
| security-framework | 3.2.0 | [Cargo.lock:2185](https://github.com/linkerd/linkerd2/blob/eadc1acf79ad2e766afbdceadb77f1594296fd77/Cargo.lock#L2185) |
| security-framework-sys | 2.17.0 | [Cargo.lock:2198](https://github.com/linkerd/linkerd2/blob/eadc1acf79ad2e766afbdceadb77f1594296fd77/Cargo.lock#L2198) |
| selfsigned | 5.5.0 | [web/app/yarn.lock:8856](https://github.com/linkerd/linkerd2/blob/eadc1acf79ad2e766afbdceadb77f1594296fd77/web/app/yarn.lock#L8856) |
| sha1 | 0.10.6 | [Cargo.lock:2291](https://github.com/linkerd/linkerd2/blob/eadc1acf79ad2e766afbdceadb77f1594296fd77/Cargo.lock#L2291) |
| sha2 | 0.10.9 | [Cargo.lock:2302](https://github.com/linkerd/linkerd2/blob/eadc1acf79ad2e766afbdceadb77f1594296fd77/Cargo.lock#L2302) |

See [about these files](../../../README.md#about-these-files).
