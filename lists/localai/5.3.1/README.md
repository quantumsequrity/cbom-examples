# LocalAI 5.3.1

The cryptography in the source of [LocalAI](https://github.com/mudler/LocalAI) 5.3.1, listed with [qnsqy-cbom](https://github.com/quantumsequrity/qnsqy-cbom) 1.2.0 on 30 December 2026.

**[localai.cbom.json](localai.cbom.json)** is the list as a CycloneDX 1.7 file. The tables below leave out tests, benchmarks, examples and the folders `scripts` and `.github`. The file has these places, too.

Make it yourself:

```
git clone --depth 1 --branch v5.3.1 https://github.com/mudler/LocalAI
npx qnsqy-cbom scan LocalAI --target-name LocalAI --target-version 5.3.1 --output localai.cbom.json
```

## Algorithms

| Algorithm | Where |
|---|---|
| AES | [android/native/app/src/main/java/io/localai/client/p2p/DeviceCredentials.kt:58](https://github.com/mudler/LocalAI/blob/70f6c9233660a8ffca77c61b27b17b7f6ef3e0e5/android/native/app/src/main/java/io/localai/client/p2p/DeviceCredentials.kt#L58)<br>[core/services/addons/recovery/portable_archive.go:55](https://github.com/mudler/LocalAI/blob/70f6c9233660a8ffca77c61b27b17b7f6ef3e0e5/core/services/addons/recovery/portable_archive.go#L55)<br>[core/services/remotes/seal.go:31](https://github.com/mudler/LocalAI/blob/70f6c9233660a8ffca77c61b27b17b7f6ef3e0e5/core/services/remotes/seal.go#L31)<br>and 1 more |
| AES-256-GCM | [android/native/app/src/main/java/io/localai/client/p2p/DeviceCredentials.kt:61](https://github.com/mudler/LocalAI/blob/70f6c9233660a8ffca77c61b27b17b7f6ef3e0e5/android/native/app/src/main/java/io/localai/client/p2p/DeviceCredentials.kt#L61) |
| AES-GCM | [android/native/app/src/main/java/io/localai/client/p2p/DeviceCredentials.kt:36](https://github.com/mudler/LocalAI/blob/70f6c9233660a8ffca77c61b27b17b7f6ef3e0e5/android/native/app/src/main/java/io/localai/client/p2p/DeviceCredentials.kt#L36)<br>[android/native/app/src/main/java/io/localai/client/p2p/DeviceCredentials.kt:46](https://github.com/mudler/LocalAI/blob/70f6c9233660a8ffca77c61b27b17b7f6ef3e0e5/android/native/app/src/main/java/io/localai/client/p2p/DeviceCredentials.kt#L46)<br>[core/services/addons/recovery/portable_archive.go:59](https://github.com/mudler/LocalAI/blob/70f6c9233660a8ffca77c61b27b17b7f6ef3e0e5/core/services/addons/recovery/portable_archive.go#L59)<br>and 2 more |
| Argon2id | [core/services/addons/recovery/portable_archive.go:53](https://github.com/mudler/LocalAI/blob/70f6c9233660a8ffca77c61b27b17b7f6ef3e0e5/core/services/addons/recovery/portable_archive.go#L53) |
| bcrypt | [core/http/auth/password.go:101](https://github.com/mudler/LocalAI/blob/70f6c9233660a8ffca77c61b27b17b7f6ef3e0e5/core/http/auth/password.go#L101)<br>[core/http/auth/password.go:107](https://github.com/mudler/LocalAI/blob/70f6c9233660a8ffca77c61b27b17b7f6ef3e0e5/core/http/auth/password.go#L107) |
| ECDSA | [pkg/oci/cosignverify/manual_authority.go:88](https://github.com/mudler/LocalAI/blob/70f6c9233660a8ffca77c61b27b17b7f6ef3e0e5/pkg/oci/cosignverify/manual_authority.go#L88) |
| ECDSA-P-256 | [core/http/tlsconf/tlsconf.go:190](https://github.com/mudler/LocalAI/blob/70f6c9233660a8ffca77c61b27b17b7f6ef3e0e5/core/http/tlsconf/tlsconf.go#L190)<br>[core/services/cloudproxy/mitm/ca.go:70](https://github.com/mudler/LocalAI/blob/70f6c9233660a8ffca77c61b27b17b7f6ef3e0e5/core/services/cloudproxy/mitm/ca.go#L70)<br>[core/services/cloudproxy/mitm/leaf.go:65](https://github.com/mudler/LocalAI/blob/70f6c9233660a8ffca77c61b27b17b7f6ef3e0e5/core/services/cloudproxy/mitm/leaf.go#L65) |
| Ed25519 | [core/services/addons/gateway/forwarding.go:101](https://github.com/mudler/LocalAI/blob/70f6c9233660a8ffca77c61b27b17b7f6ef3e0e5/core/services/addons/gateway/forwarding.go#L101)<br>[core/services/addons/gateway/forwarding.go:135](https://github.com/mudler/LocalAI/blob/70f6c9233660a8ffca77c61b27b17b7f6ef3e0e5/core/services/addons/gateway/forwarding.go#L135)<br>[core/services/addons/gateway/keys.go:81](https://github.com/mudler/LocalAI/blob/70f6c9233660a8ffca77c61b27b17b7f6ef3e0e5/core/services/addons/gateway/keys.go#L81)<br>and 7 more |
| HMAC-SHA-256 | [core/http/auth/apikeys.go:49](https://github.com/mudler/LocalAI/blob/70f6c9233660a8ffca77c61b27b17b7f6ef3e0e5/core/http/auth/apikeys.go#L49)<br>[core/services/addons/publishers/store.go:156](https://github.com/mudler/LocalAI/blob/70f6c9233660a8ffca77c61b27b17b7f6ef3e0e5/core/services/addons/publishers/store.go#L156)<br>[core/services/nodes/router.go:3048](https://github.com/mudler/LocalAI/blob/70f6c9233660a8ffca77c61b27b17b7f6ef3e0e5/core/services/nodes/router.go#L3048)<br>and 5 more |
| MD5 | [pkg/utils/hash.go:9](https://github.com/mudler/LocalAI/blob/70f6c9233660a8ffca77c61b27b17b7f6ef3e0e5/pkg/utils/hash.go#L9)<br>`android/native/gradle/wrapper/gradle-wrapper.jar!/org/gradle/wrapper/GradleWrapperMain.class` |
| SHA-1 | [pkg/modelartifacts/materializer.go:742](https://github.com/mudler/LocalAI/blob/70f6c9233660a8ffca77c61b27b17b7f6ef3e0e5/pkg/modelartifacts/materializer.go#L742) |
| SHA-256 | [Makefile:1111](https://github.com/mudler/LocalAI/blob/70f6c9233660a8ffca77c61b27b17b7f6ef3e0e5/Makefile#L1111)<br>[Makefile:1114](https://github.com/mudler/LocalAI/blob/70f6c9233660a8ffca77c61b27b17b7f6ef3e0e5/Makefile#L1114)<br>[Makefile:1116](https://github.com/mudler/LocalAI/blob/70f6c9233660a8ffca77c61b27b17b7f6ef3e0e5/Makefile#L1116)<br>and 260 more |
| SHA-512 | [addons/sandbox/package/fetch-runtime.sh:38](https://github.com/mudler/LocalAI/blob/70f6c9233660a8ffca77c61b27b17b7f6ef3e0e5/addons/sandbox/package/fetch-runtime.sh#L38)<br>[launcher/src/main/checksum.ts:45](https://github.com/mudler/LocalAI/blob/70f6c9233660a8ffca77c61b27b17b7f6ef3e0e5/launcher/src/main/checksum.ts#L45) |

## Settings of TLS and other protocols

| Protocol | Set in | Where |
|---|---|---|
| PostgreSQL connection | settings file | [docker-compose.distributed.yaml:106](https://github.com/mudler/LocalAI/blob/70f6c9233660a8ffca77c61b27b17b7f6ef3e0e5/docker-compose.distributed.yaml#L106) |
| PostgreSQL connection | settings file | [docker-compose.distributed.yaml:125](https://github.com/mudler/LocalAI/blob/70f6c9233660a8ffca77c61b27b17b7f6ef3e0e5/docker-compose.distributed.yaml#L125) |
| PostgreSQL connection | settings file | [docker-compose.distributed.yaml:170](https://github.com/mudler/LocalAI/blob/70f6c9233660a8ffca77c61b27b17b7f6ef3e0e5/docker-compose.distributed.yaml#L170) |
| PostgreSQL connection | settings file | [docker-compose.distributed.yaml:173](https://github.com/mudler/LocalAI/blob/70f6c9233660a8ffca77c61b27b17b7f6ef3e0e5/docker-compose.distributed.yaml#L173) |
| TLS 1.2 | code | [website/static/install.ps1:295](https://github.com/mudler/LocalAI/blob/70f6c9233660a8ffca77c61b27b17b7f6ef3e0e5/website/static/install.ps1#L295) |
| TLS 1.2 and 1.3 | Go program | [addons/home-assistant/internal/haapi/client.go:186](https://github.com/mudler/LocalAI/blob/70f6c9233660a8ffca77c61b27b17b7f6ef3e0e5/addons/home-assistant/internal/haapi/client.go#L186)<br>[addons/jellyfin/internal/jfapi/client.go:169](https://github.com/mudler/LocalAI/blob/70f6c9233660a8ffca77c61b27b17b7f6ef3e0e5/addons/jellyfin/internal/jfapi/client.go#L169)<br>[addons/mail/internal/dial/dial.go:82](https://github.com/mudler/LocalAI/blob/70f6c9233660a8ffca77c61b27b17b7f6ef3e0e5/addons/mail/internal/dial/dial.go#L82)<br>and 11 more |
| TLS 1.2 and 1.3 | shell script | [.docker/llama-cpp-compile.sh:51](https://github.com/mudler/LocalAI/blob/70f6c9233660a8ffca77c61b27b17b7f6ef3e0e5/.docker/llama-cpp-compile.sh#L51) |
| TLS 1.2 and 1.3 | shell script | [backend/Dockerfile.python:204](https://github.com/mudler/LocalAI/blob/70f6c9233660a8ffca77c61b27b17b7f6ef3e0e5/backend/Dockerfile.python#L204) |
| TLS 1.2 and 1.3 | shell script | [backend/Dockerfile.rust:33](https://github.com/mudler/LocalAI/blob/70f6c9233660a8ffca77c61b27b17b7f6ef3e0e5/backend/Dockerfile.rust#L33) |
| TLS 1.3 | Go program | [core/http/tlsconf/tlsconf.go:100](https://github.com/mudler/LocalAI/blob/70f6c9233660a8ffca77c61b27b17b7f6ef3e0e5/core/http/tlsconf/tlsconf.go#L100) |
| TLS 1.3 | Go program | [core/http/tlsconf/tlsconf.go:86](https://github.com/mudler/LocalAI/blob/70f6c9233660a8ffca77c61b27b17b7f6ef3e0e5/core/http/tlsconf/tlsconf.go#L86) |
| TLS 1.3 | Go program | [core/services/addons/gateway/carrier.go:114](https://github.com/mudler/LocalAI/blob/70f6c9233660a8ffca77c61b27b17b7f6ef3e0e5/core/services/addons/gateway/carrier.go#L114) |
| TLS 1.3 | Go program | [core/services/addons/gateway/carrier.go:98](https://github.com/mudler/LocalAI/blob/70f6c9233660a8ffca77c61b27b17b7f6ef3e0e5/core/services/addons/gateway/carrier.go#L98) |
| TLS 1.3 | code | [website/static/install.ps1:296](https://github.com/mudler/LocalAI/blob/70f6c9233660a8ffca77c61b27b17b7f6ef3e0e5/website/static/install.ps1#L296) |

## Libraries of cryptography

| Library | Version | Where |
|---|---|---|
| @noble/hashes | 1.8.0 | [launcher/package-lock.json:1119](https://github.com/mudler/LocalAI/blob/70f6c9233660a8ffca77c61b27b17b7f6ef3e0e5/launcher/package-lock.json#L1119) |
| @peculiar/webcrypto | 1.7.2 | [launcher/package-lock.json:1180](https://github.com/mudler/LocalAI/blob/70f6c9233660a8ffca77c61b27b17b7f6ef3e0e5/launcher/package-lock.json#L1180) |
| github.com/cloudflare/circl | v1.6.3 | [go.mod:302](https://github.com/mudler/LocalAI/blob/70f6c9233660a8ffca77c61b27b17b7f6ef3e0e5/go.mod#L302) |
| github.com/decred/dcrd/dcrec/secp256k1 | v4.4.1 | [android/p2pmobile/go.mod:19](https://github.com/mudler/LocalAI/blob/70f6c9233660a8ffca77c61b27b17b7f6ef3e0e5/android/p2pmobile/go.mod#L19)<br>[go.mod:415](https://github.com/mudler/LocalAI/blob/70f6c9233660a8ffca77c61b27b17b7f6ef3e0e5/go.mod#L415) |
| github.com/digitorus/pkcs7 | v0.0.0-20230818184609-3a137a874352 | [go.mod:217](https://github.com/mudler/LocalAI/blob/70f6c9233660a8ffca77c61b27b17b7f6ef3e0e5/go.mod#L217) |
| github.com/flynn/noise | v1.1.0 | [android/p2pmobile/go.mod:22](https://github.com/mudler/LocalAI/blob/70f6c9233660a8ffca77c61b27b17b7f6ef3e0e5/android/p2pmobile/go.mod#L22)<br>[go.mod:423](https://github.com/mudler/LocalAI/blob/70f6c9233660a8ffca77c61b27b17b7f6ef3e0e5/go.mod#L423) |
| github.com/go-jose/go-jose | v4.1.6 | [go.mod:223](https://github.com/mudler/LocalAI/blob/70f6c9233660a8ffca77c61b27b17b7f6ef3e0e5/go.mod#L223) |
| github.com/golang-jwt/jwt | v5.3.1 | [go.mod:245](https://github.com/mudler/LocalAI/blob/70f6c9233660a8ffca77c61b27b17b7f6ef3e0e5/go.mod#L245) |
| github.com/minio/sha256-simd | v1.0.1 | [android/p2pmobile/go.mod:63](https://github.com/mudler/LocalAI/blob/70f6c9233660a8ffca77c61b27b17b7f6ef3e0e5/android/p2pmobile/go.mod#L63)<br>[go.mod:478](https://github.com/mudler/LocalAI/blob/70f6c9233660a8ffca77c61b27b17b7f6ef3e0e5/go.mod#L478) |
| github.com/nats-io/nkeys | v0.4.15 | [go.mod:56](https://github.com/mudler/LocalAI/blob/70f6c9233660a8ffca77c61b27b17b7f6ef3e0e5/go.mod#L56) |
| github.com/pion/dtls | v3.1.13 | [android/p2pmobile/go.mod:79](https://github.com/mudler/LocalAI/blob/70f6c9233660a8ffca77c61b27b17b7f6ef3e0e5/android/p2pmobile/go.mod#L79) |
| github.com/pion/dtls | v3.1.4 | [go.mod:363](https://github.com/mudler/LocalAI/blob/70f6c9233660a8ffca77c61b27b17b7f6ef3e0e5/go.mod#L363) |
| github.com/pion/srtp | v3.0.10 | [android/p2pmobile/go.mod:89](https://github.com/mudler/LocalAI/blob/70f6c9233660a8ffca77c61b27b17b7f6ef3e0e5/android/p2pmobile/go.mod#L89)<br>[go.mod:373](https://github.com/mudler/LocalAI/blob/70f6c9233660a8ffca77c61b27b17b7f6ef3e0e5/go.mod#L373) |
| github.com/ProtonMail/go-crypto | v1.1.6 | [go.mod:301](https://github.com/mudler/LocalAI/blob/70f6c9233660a8ffca77c61b27b17b7f6ef3e0e5/go.mod#L301) |
| github.com/quic-go/quic-go | v0.60.0 | [android/p2pmobile/go.mod:101](https://github.com/mudler/LocalAI/blob/70f6c9233660a8ffca77c61b27b17b7f6ef3e0e5/android/p2pmobile/go.mod#L101)<br>[go.mod:511](https://github.com/mudler/LocalAI/blob/70f6c9233660a8ffca77c61b27b17b7f6ef3e0e5/go.mod#L511) |
| github.com/youmark/pkcs8 | v0.0.0-20240726163527-a2c0da244d78 | [go.mod:154](https://github.com/mudler/LocalAI/blob/70f6c9233660a8ffca77c61b27b17b7f6ef3e0e5/go.mod#L154) |
| golang.org/x/crypto | v0.57.0 | [go.mod:536](https://github.com/mudler/LocalAI/blob/70f6c9233660a8ffca77c61b27b17b7f6ef3e0e5/go.mod#L536) |
| golang.org/x/crypto | v0.59.0 | [android/p2pmobile/go.mod:118](https://github.com/mudler/LocalAI/blob/70f6c9233660a8ffca77c61b27b17b7f6ef3e0e5/android/p2pmobile/go.mod#L118) |
| hmac-sha256 | 1.1.14 | [backend/rust/kokoros/Cargo.lock:700](https://github.com/mudler/LocalAI/blob/70f6c9233660a8ffca77c61b27b17b7f6ef3e0e5/backend/rust/kokoros/Cargo.lock#L700) |
| jose | 6.2.1 | [core/http/react-ui/package-lock.json:5330](https://github.com/mudler/LocalAI/blob/70f6c9233660a8ffca77c61b27b17b7f6ef3e0e5/core/http/react-ui/package-lock.json#L5330) |
| lukechampine.com/blake3 | v1.4.1 | [android/p2pmobile/go.mod:133](https://github.com/mudler/LocalAI/blob/70f6c9233660a8ffca77c61b27b17b7f6ef3e0e5/android/p2pmobile/go.mod#L133)<br>[go.mod:549](https://github.com/mudler/LocalAI/blob/70f6c9233660a8ffca77c61b27b17b7f6ef3e0e5/go.mod#L549) |
| native-tls | 0.2.18 | [backend/rust/kokoros/Cargo.lock:1251](https://github.com/mudler/LocalAI/blob/70f6c9233660a8ffca77c61b27b17b7f6ef3e0e5/backend/rust/kokoros/Cargo.lock#L1251) |
| OkHttp TLS | not named there | [android/native/app/build.gradle:148](https://github.com/mudler/LocalAI/blob/70f6c9233660a8ffca77c61b27b17b7f6ef3e0e5/android/native/app/build.gradle#L148) |
| openssl-sys | 0.9.117 | [backend/rust/kokoros/Cargo.lock:1426](https://github.com/mudler/LocalAI/blob/70f6c9233660a8ffca77c61b27b17b7f6ef3e0e5/backend/rust/kokoros/Cargo.lock#L1426) |
| pkijs | 3.4.3 | [launcher/package-lock.json:5141](https://github.com/mudler/LocalAI/blob/70f6c9233660a8ffca77c61b27b17b7f6ef3e0e5/launcher/package-lock.json#L5141) |
| pyca/cryptography | 50.0.2 | [addons/sandbox/images/guest/python-requirements.txt:16](https://github.com/mudler/LocalAI/blob/70f6c9233660a8ffca77c61b27b17b7f6ef3e0e5/addons/sandbox/images/guest/python-requirements.txt#L16) |
| ring | 0.17.14 | [backend/rust/kokoros/Cargo.lock:1801](https://github.com/mudler/LocalAI/blob/70f6c9233660a8ffca77c61b27b17b7f6ef3e0e5/backend/rust/kokoros/Cargo.lock#L1801) |
| rust-openssl | 0.10.81 | [backend/rust/kokoros/Cargo.lock:1395](https://github.com/mudler/LocalAI/blob/70f6c9233660a8ffca77c61b27b17b7f6ef3e0e5/backend/rust/kokoros/Cargo.lock#L1395) |
| rustls | 0.23.46 | [backend/rust/kokoros/Cargo.lock:1847](https://github.com/mudler/LocalAI/blob/70f6c9233660a8ffca77c61b27b17b7f6ef3e0e5/backend/rust/kokoros/Cargo.lock#L1847) |
| rustls-webpki | 0.103.15 | [backend/rust/kokoros/Cargo.lock:1869](https://github.com/mudler/LocalAI/blob/70f6c9233660a8ffca77c61b27b17b7f6ef3e0e5/backend/rust/kokoros/Cargo.lock#L1869) |
| schannel | 0.1.29 | [backend/rust/kokoros/Cargo.lock:1892](https://github.com/mudler/LocalAI/blob/70f6c9233660a8ffca77c61b27b17b7f6ef3e0e5/backend/rust/kokoros/Cargo.lock#L1892) |
| security-framework | 3.7.0 | [backend/rust/kokoros/Cargo.lock:1907](https://github.com/mudler/LocalAI/blob/70f6c9233660a8ffca77c61b27b17b7f6ef3e0e5/backend/rust/kokoros/Cargo.lock#L1907) |
| security-framework-sys | 2.17.0 | [backend/rust/kokoros/Cargo.lock:1920](https://github.com/mudler/LocalAI/blob/70f6c9233660a8ffca77c61b27b17b7f6ef3e0e5/backend/rust/kokoros/Cargo.lock#L1920) |
| sha2 | 0.10.9 | [backend/rust/kokoros/Cargo.lock:1991](https://github.com/mudler/LocalAI/blob/70f6c9233660a8ffca77c61b27b17b7f6ef3e0e5/backend/rust/kokoros/Cargo.lock#L1991) |
| webcrypto-core | 1.9.2 | [launcher/package-lock.json:6678](https://github.com/mudler/LocalAI/blob/70f6c9233660a8ffca77c61b27b17b7f6ef3e0e5/launcher/package-lock.json#L6678) |

See [about these files](../../../README.md#about-these-files).
