# Synapse 1.167.1

The cryptography in the source of [Synapse](https://github.com/element-hq/synapse) 1.167.1, listed with [qnsqy-cbom](https://github.com/quantumsequrity/qnsqy-cbom) 1.2.0 on 30 December 2026.

**[synapse.cbom.json](synapse.cbom.json)** is the list as a CycloneDX 1.7 file. The tables below leave out tests, examples, documentation and the folders `.github` and `scripts-dev`. The file has these places too, and also 1 public key, which the tables do not show.

Make it yourself:

```
git clone --depth 1 --branch v1.167.1 https://github.com/element-hq/synapse
npx qnsqy-cbom scan synapse --target-name Synapse --target-version 1.167.1 --output synapse.cbom.json
```

## Algorithms

| Algorithm | Where |
|---|---|
| AES-128 | [synapse/crypto/context_factory.py:98](https://github.com/element-hq/synapse/blob/9a0ba17428e6213c923c8e7c1bb5ccb236f19878/synapse/crypto/context_factory.py#L98) |
| AES-256 | [docker/conf-workers/nginx.conf.j2:22](https://github.com/element-hq/synapse/blob/9a0ba17428e6213c923c8e7c1bb5ccb236f19878/docker/conf-workers/nginx.conf.j2#L22)<br>[synapse/crypto/context_factory.py:98](https://github.com/element-hq/synapse/blob/9a0ba17428e6213c923c8e7c1bb5ccb236f19878/synapse/crypto/context_factory.py#L98) |
| AES-GCM | [docker/conf-workers/nginx.conf.j2:22](https://github.com/element-hq/synapse/blob/9a0ba17428e6213c923c8e7c1bb5ccb236f19878/docker/conf-workers/nginx.conf.j2#L22)<br>[synapse/crypto/context_factory.py:98](https://github.com/element-hq/synapse/blob/9a0ba17428e6213c923c8e7c1bb5ccb236f19878/synapse/crypto/context_factory.py#L98) |
| bcrypt | [synapse/&#95;scripts/hash_password.py:86](https://github.com/element-hq/synapse/blob/9a0ba17428e6213c923c8e7c1bb5ccb236f19878/synapse/_scripts/hash_password.py#L86)<br>[synapse/&#95;scripts/hash_password.py:88](https://github.com/element-hq/synapse/blob/9a0ba17428e6213c923c8e7c1bb5ccb236f19878/synapse/_scripts/hash_password.py#L88)<br>[synapse/handlers/auth.py:1697](https://github.com/element-hq/synapse/blob/9a0ba17428e6213c923c8e7c1bb5ccb236f19878/synapse/handlers/auth.py#L1697)<br>and 2 more |
| BLAKE2b-128 | [synapse/handlers/sync.py:2928](https://github.com/element-hq/synapse/blob/9a0ba17428e6213c923c8e7c1bb5ccb236f19878/synapse/handlers/sync.py#L2928)<br>[synapse/handlers/sync.py:2933](https://github.com/element-hq/synapse/blob/9a0ba17428e6213c923c8e7c1bb5ccb236f19878/synapse/handlers/sync.py#L2933) |
| BLAKE2b-512 | [rust/build.rs:42](https://github.com/element-hq/synapse/blob/9a0ba17428e6213c923c8e7c1bb5ccb236f19878/rust/build.rs#L42)<br>[synapse/util/rust.py:80](https://github.com/element-hq/synapse/blob/9a0ba17428e6213c923c8e7c1bb5ccb236f19878/synapse/util/rust.py#L80) |
| ChaCha20-Poly1305 | [synapse/crypto/context_factory.py:98](https://github.com/element-hq/synapse/blob/9a0ba17428e6213c923c8e7c1bb5ccb236f19878/synapse/crypto/context_factory.py#L98) |
| ECDHE | [docker/conf-workers/nginx.conf.j2:22](https://github.com/element-hq/synapse/blob/9a0ba17428e6213c923c8e7c1bb5ccb236f19878/docker/conf-workers/nginx.conf.j2#L22)<br>[synapse/crypto/context_factory.py:98](https://github.com/element-hq/synapse/blob/9a0ba17428e6213c923c8e7c1bb5ccb236f19878/synapse/crypto/context_factory.py#L98) |
| ECDHE-P-384 | [docker/conf-workers/nginx.conf.j2:23](https://github.com/element-hq/synapse/blob/9a0ba17428e6213c923c8e7c1bb5ccb236f19878/docker/conf-workers/nginx.conf.j2#L23) |
| Ed25519 | [rust/src/federation_client/signing.rs:61](https://github.com/element-hq/synapse/blob/9a0ba17428e6213c923c8e7c1bb5ccb236f19878/rust/src/federation_client/signing.rs#L61) |
| FFDHE | [docker/conf-workers/nginx.conf.j2:22](https://github.com/element-hq/synapse/blob/9a0ba17428e6213c923c8e7c1bb5ccb236f19878/docker/conf-workers/nginx.conf.j2#L22) |
| HMAC-SHA-1 | [synapse/&#95;scripts/register_new_matrix_user.py:78](https://github.com/element-hq/synapse/blob/9a0ba17428e6213c923c8e7c1bb5ccb236f19878/synapse/_scripts/register_new_matrix_user.py#L78)<br>[synapse/rest/admin/users.py:670](https://github.com/element-hq/synapse/blob/9a0ba17428e6213c923c8e7c1bb5ccb236f19878/synapse/rest/admin/users.py#L670)<br>[synapse/rest/client/voip.py:61](https://github.com/element-hq/synapse/blob/9a0ba17428e6213c923c8e7c1bb5ccb236f19878/synapse/rest/client/voip.py#L61) |
| HMAC-SHA-256 | [synapse/api/urls.py:62](https://github.com/element-hq/synapse/blob/9a0ba17428e6213c923c8e7c1bb5ccb236f19878/synapse/api/urls.py#L62)<br>[synapse/rest/consent/consent_resource.py:202](https://github.com/element-hq/synapse/blob/9a0ba17428e6213c923c8e7c1bb5ccb236f19878/synapse/rest/consent/consent_resource.py#L202) |
| RSA | [synapse/util/manhole.py:37](https://github.com/element-hq/synapse/blob/9a0ba17428e6213c923c8e7c1bb5ccb236f19878/synapse/util/manhole.py#L37) |
| SHA-1 | [synapse/state/v1.py:367](https://github.com/element-hq/synapse/blob/9a0ba17428e6213c923c8e7c1bb5ccb236f19878/synapse/state/v1.py#L367) |
| SHA-256 | [rust/src/events/utils.rs:87](https://github.com/element-hq/synapse/blob/9a0ba17428e6213c923c8e7c1bb5ccb236f19878/rust/src/events/utils.rs#L87)<br>[rust/src/rendezvous/session.rs:35](https://github.com/element-hq/synapse/blob/9a0ba17428e6213c923c8e7c1bb5ccb236f19878/rust/src/rendezvous/session.rs#L35)<br>[rust/src/rendezvous/session.rs:52](https://github.com/element-hq/synapse/blob/9a0ba17428e6213c923c8e7c1bb5ccb236f19878/rust/src/rendezvous/session.rs#L52)<br>and 10 more |

## Chosen at run time

The list has the place of each of these calls. Most often the algorithm comes from a variable, a setting or a key. In the file they stand under "Unknown (chosen at run time)".

| Call | Where |
|---|---|
| `authlib.jose.JsonWebToken` | [synapse/handlers/jwt.py:65](https://github.com/element-hq/synapse/blob/9a0ba17428e6213c923c8e7c1bb5ccb236f19878/synapse/handlers/jwt.py#L65) |
| `authlib.jose.JsonWebToken` | [synapse/handlers/oidc.py:943](https://github.com/element-hq/synapse/blob/9a0ba17428e6213c923c8e7c1bb5ccb236f19878/synapse/handlers/oidc.py#L943) |
| `authlib.jose.JsonWebToken` | [synapse/handlers/oidc.py:978](https://github.com/element-hq/synapse/blob/9a0ba17428e6213c923c8e7c1bb5ccb236f19878/synapse/handlers/oidc.py#L978) |
| `authlib.jose.JsonWebToken` | [synapse/handlers/oidc.py:1634](https://github.com/element-hq/synapse/blob/9a0ba17428e6213c923c8e7c1bb5ccb236f19878/synapse/handlers/oidc.py#L1634) |

## TLS settings

| Protocol | Set in | Where |
|---|---|---|
| TLS | code | [synapse/crypto/context_factory.py:84](https://github.com/element-hq/synapse/blob/9a0ba17428e6213c923c8e7c1bb5ccb236f19878/synapse/crypto/context_factory.py#L84)<br>[synapse/http/client.py:1343](https://github.com/element-hq/synapse/blob/9a0ba17428e6213c923c8e7c1bb5ccb236f19878/synapse/http/client.py#L1343) |
| TLS | pyOpenSSL | [synapse/crypto/context_factory.py:98](https://github.com/element-hq/synapse/blob/9a0ba17428e6213c923c8e7c1bb5ccb236f19878/synapse/crypto/context_factory.py#L98) |
| TLS 1.0, 1.1, 1.2 and 1.3 | nginx | [docker/conf-workers/nginx.conf.j2:20](https://github.com/element-hq/synapse/blob/9a0ba17428e6213c923c8e7c1bb5ccb236f19878/docker/conf-workers/nginx.conf.j2#L20) |

## Libraries of cryptography

| Library | Version | Where |
|---|---|---|
| Authlib | 1.9.1 | [poetry.lock:29](https://github.com/element-hq/synapse/blob/9a0ba17428e6213c923c8e7c1bb5ccb236f19878/poetry.lock#L29) |
| bcrypt | 5.0.0 | [poetry.lock:78](https://github.com/element-hq/synapse/blob/9a0ba17428e6213c923c8e7c1bb5ccb236f19878/poetry.lock#L78) |
| blake2 | 0.11.0 | [Cargo.lock:63](https://github.com/element-hq/synapse/blob/9a0ba17428e6213c923c8e7c1bb5ccb236f19878/Cargo.lock#L63) |
| chacha20 | 0.10.1 | [Cargo.lock:129](https://github.com/element-hq/synapse/blob/9a0ba17428e6213c923c8e7c1bb5ccb236f19878/Cargo.lock#L129) |
| curve25519-dalek | 5.0.0 | [Cargo.lock:223](https://github.com/element-hq/synapse/blob/9a0ba17428e6213c923c8e7c1bb5ccb236f19878/Cargo.lock#L223) |
| ed25519 | 3.0.0 | [Cargo.lock:283](https://github.com/element-hq/synapse/blob/9a0ba17428e6213c923c8e7c1bb5ccb236f19878/Cargo.lock#L283) |
| ed25519-dalek | 3.0.0 | [Cargo.lock:292](https://github.com/element-hq/synapse/blob/9a0ba17428e6213c923c8e7c1bb5ccb236f19878/Cargo.lock#L292) |
| hmac | 0.13.0 | [Cargo.lock:546](https://github.com/element-hq/synapse/blob/9a0ba17428e6213c923c8e7c1bb5ccb236f19878/Cargo.lock#L546) |
| joserfc | 1.7.7 | [poetry.lock:1066](https://github.com/element-hq/synapse/blob/9a0ba17428e6213c923c8e7c1bb5ccb236f19878/poetry.lock#L1066) |
| md-5 | 0.11.0 | [Cargo.lock:929](https://github.com/element-hq/synapse/blob/9a0ba17428e6213c923c8e7c1bb5ccb236f19878/Cargo.lock#L929) |
| pyca/cryptography | 50.0.1 | [poetry.lock:482](https://github.com/element-hq/synapse/blob/9a0ba17428e6213c923c8e7c1bb5ccb236f19878/poetry.lock#L482) |
| PyJWT | 2.15.1 | [poetry.lock:2207](https://github.com/element-hq/synapse/blob/9a0ba17428e6213c923c8e7c1bb5ccb236f19878/poetry.lock#L2207) |
| PyNaCl | 1.6.2 | [poetry.lock:2254](https://github.com/element-hq/synapse/blob/9a0ba17428e6213c923c8e7c1bb5ccb236f19878/poetry.lock#L2254) |
| pyOpenSSL | 26.4.0 | [poetry.lock:2296](https://github.com/element-hq/synapse/blob/9a0ba17428e6213c923c8e7c1bb5ccb236f19878/poetry.lock#L2296) |
| ring | 0.17.14 | [Cargo.lock:1378](https://github.com/element-hq/synapse/blob/9a0ba17428e6213c923c8e7c1bb5ccb236f19878/Cargo.lock#L1378) |
| rustls | 0.23.46 | [Cargo.lock:1407](https://github.com/element-hq/synapse/blob/9a0ba17428e6213c923c8e7c1bb5ccb236f19878/Cargo.lock#L1407) |
| rustls-webpki | 0.103.16 | [Cargo.lock:1443](https://github.com/element-hq/synapse/blob/9a0ba17428e6213c923c8e7c1bb5ccb236f19878/Cargo.lock#L1443) |
| schannel | 0.1.27 | [Cargo.lock:1466](https://github.com/element-hq/synapse/blob/9a0ba17428e6213c923c8e7c1bb5ccb236f19878/Cargo.lock#L1466) |
| security-framework | 3.2.0 | [Cargo.lock:1481](https://github.com/element-hq/synapse/blob/9a0ba17428e6213c923c8e7c1bb5ccb236f19878/Cargo.lock#L1481) |
| security-framework-sys | 2.14.0 | [Cargo.lock:1494](https://github.com/element-hq/synapse/blob/9a0ba17428e6213c923c8e7c1bb5ccb236f19878/Cargo.lock#L1494) |
| sha1 | 0.10.6 | [Cargo.lock:1565](https://github.com/element-hq/synapse/blob/9a0ba17428e6213c923c8e7c1bb5ccb236f19878/Cargo.lock#L1565) |
| sha2 | 0.11.0 | [Cargo.lock:1576](https://github.com/element-hq/synapse/blob/9a0ba17428e6213c923c8e7c1bb5ccb236f19878/Cargo.lock#L1576) |

See [about these files](../../../README.md#about-these-files).
