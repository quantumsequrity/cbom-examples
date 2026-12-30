# Envoy 1.40.2

The cryptography in the source of [Envoy](https://github.com/envoyproxy/envoy) 1.40.2, listed with [qnsqy-cbom](https://github.com/quantumsequrity/qnsqy-cbom) 1.2.0 on 30 December 2026.

**[envoy.cbom.json](envoy.cbom.json)** is the list as a CycloneDX 1.7 file. The tables below leave out tests, examples and documentation. The file has these places too, and also 4 public keys, which the tables do not show. The scan did not read `mobile/library/common/config/certificates.inc`.

Make it yourself:

```
git clone --depth 1 --branch v1.40.2 https://github.com/envoyproxy/envoy
npx qnsqy-cbom scan envoy --ignore mobile/library/common/config/certificates.inc --target-name Envoy --target-version 1.40.2 --output envoy.cbom.json
```

## Algorithms

| Algorithm | Where |
|---|---|
| AES-256-CBC | [source/common/tls/server_context_impl.cc:370](https://github.com/envoyproxy/envoy/blob/b2d89e0ae53916f28770771fbdd49c5c99c5c5a2/source/common/tls/server_context_impl.cc#L370)<br>[source/extensions/filters/http/oauth2/filter.cc:550](https://github.com/envoyproxy/envoy/blob/b2d89e0ae53916f28770771fbdd49c5c99c5c5a2/source/extensions/filters/http/oauth2/filter.cc#L550)<br>[source/extensions/filters/http/oauth2/filter.cc:599](https://github.com/envoyproxy/envoy/blob/b2d89e0ae53916f28770771fbdd49c5c99c5c5a2/source/extensions/filters/http/oauth2/filter.cc#L599) |
| AES-256-GCM | [source/extensions/filters/http/oauth2/filter.cc:667](https://github.com/envoyproxy/envoy/blob/b2d89e0ae53916f28770771fbdd49c5c99c5c5a2/source/extensions/filters/http/oauth2/filter.cc#L667)<br>[source/extensions/filters/http/oauth2/filter.cc:748](https://github.com/envoyproxy/envoy/blob/b2d89e0ae53916f28770771fbdd49c5c99c5c5a2/source/extensions/filters/http/oauth2/filter.cc#L748) |
| EC-P-256 | [source/extensions/common/aws/signers/sigv4a_key_derivation.cc:70](https://github.com/envoyproxy/envoy/blob/b2d89e0ae53916f28770771fbdd49c5c99c5c5a2/source/extensions/common/aws/signers/sigv4a_key_derivation.cc#L70) |
| ECDSA | [source/common/jwt/verify.cc:129](https://github.com/envoyproxy/envoy/blob/b2d89e0ae53916f28770771fbdd49c5c99c5c5a2/source/common/jwt/verify.cc#L129)<br>[source/extensions/common/aws/signers/sigv4a_signer_impl.cc:71](https://github.com/envoyproxy/envoy/blob/b2d89e0ae53916f28770771fbdd49c5c99c5c5a2/source/extensions/common/aws/signers/sigv4a_signer_impl.cc#L71) |
| Ed25519 | [source/common/jwt/verify.cc:181](https://github.com/envoyproxy/envoy/blob/b2d89e0ae53916f28770771fbdd49c5c99c5c5a2/source/common/jwt/verify.cc#L181) |
| HMAC | [source/common/jwt/verify.cc:152](https://github.com/envoyproxy/envoy/blob/b2d89e0ae53916f28770771fbdd49c5c99c5c5a2/source/common/jwt/verify.cc#L152) |
| HMAC-SHA-256 | [source/common/crypto/utility_impl.cc:41](https://github.com/envoyproxy/envoy/blob/b2d89e0ae53916f28770771fbdd49c5c99c5c5a2/source/common/crypto/utility_impl.cc#L41)<br>[source/common/tls/server_context_impl.cc:395](https://github.com/envoyproxy/envoy/blob/b2d89e0ae53916f28770771fbdd49c5c99c5c5a2/source/common/tls/server_context_impl.cc#L395)<br>[source/common/tls/server_context_impl.cc:407](https://github.com/envoyproxy/envoy/blob/b2d89e0ae53916f28770771fbdd49c5c99c5c5a2/source/common/tls/server_context_impl.cc#L407) |
| MD5 | [mobile/library/java/io/envoyproxy/envoymobile/utilities/X509Util.java:327](https://github.com/envoyproxy/envoy/blob/b2d89e0ae53916f28770771fbdd49c5c99c5c5a2/mobile/library/java/io/envoyproxy/envoymobile/utilities/X509Util.java#L327)<br>[source/extensions/filters/listener/tls_inspector/tls_inspector.cc:400](https://github.com/envoyproxy/envoy/blob/b2d89e0ae53916f28770771fbdd49c5c99c5c5a2/source/extensions/filters/listener/tls_inspector/tls_inspector.cc#L400)<br>[source/extensions/tracers/opentelemetry/samplers/dynatrace/tenant_id.h:35](https://github.com/envoyproxy/envoy/blob/b2d89e0ae53916f28770771fbdd49c5c99c5c5a2/source/extensions/tracers/opentelemetry/samplers/dynatrace/tenant_id.h#L35) |
| RSA-4096 | [distribution/snakeoil-public.key:1](https://github.com/envoyproxy/envoy/blob/b2d89e0ae53916f28770771fbdd49c5c99c5c5a2/distribution/snakeoil-public.key#L1) |
| RSA-OAEP | [contrib/mysql_proxy/filters/network/source/mysql_filter.cc:381](https://github.com/envoyproxy/envoy/blob/b2d89e0ae53916f28770771fbdd49c5c99c5c5a2/contrib/mysql_proxy/filters/network/source/mysql_filter.cc#L381) |
| RSA-OAEP-SHA-1 | [contrib/mysql_proxy/filters/network/source/mysql_filter.cc:382](https://github.com/envoyproxy/envoy/blob/b2d89e0ae53916f28770771fbdd49c5c99c5c5a2/contrib/mysql_proxy/filters/network/source/mysql_filter.cc#L382) |
| RSA-PKCS1-1.5-4096 | [envoy-maintainers-public.key:1](https://github.com/envoyproxy/envoy/blob/b2d89e0ae53916f28770771fbdd49c5c99c5c5a2/envoy-maintainers-public.key#L1)<br>[releases.asc:1](https://github.com/envoyproxy/envoy/blob/b2d89e0ae53916f28770771fbdd49c5c99c5c5a2/releases.asc#L1) |
| RSA-PSS | [contrib/cryptomb/private_key_providers/source/cryptomb_private_key_provider.cc:288](https://github.com/envoyproxy/envoy/blob/b2d89e0ae53916f28770771fbdd49c5c99c5c5a2/contrib/cryptomb/private_key_providers/source/cryptomb_private_key_provider.cc#L288)<br>[contrib/kae/private_key_providers/source/kae_private_key_provider.cc:136](https://github.com/envoyproxy/envoy/blob/b2d89e0ae53916f28770771fbdd49c5c99c5c5a2/contrib/kae/private_key_providers/source/kae_private_key_provider.cc#L136)<br>[contrib/qat/private_key_providers/source/qat_private_key_provider.cc:125](https://github.com/envoyproxy/envoy/blob/b2d89e0ae53916f28770771fbdd49c5c99c5c5a2/contrib/qat/private_key_providers/source/qat_private_key_provider.cc#L125)<br>and 1 more |
| SHA-1 | [compat/openssl/source/SSL_get_signature_algorithm_digest.cc:10](https://github.com/envoyproxy/envoy/blob/b2d89e0ae53916f28770771fbdd49c5c99c5c5a2/compat/openssl/source/SSL_get_signature_algorithm_digest.cc#L10)<br>[compat/openssl/source/SSL_get_signature_algorithm_digest.cc:18](https://github.com/envoyproxy/envoy/blob/b2d89e0ae53916f28770771fbdd49c5c99c5c5a2/compat/openssl/source/SSL_get_signature_algorithm_digest.cc#L18)<br>[source/common/crypto/utility_impl.cc:158](https://github.com/envoyproxy/envoy/blob/b2d89e0ae53916f28770771fbdd49c5c99c5c5a2/source/common/crypto/utility_impl.cc#L158)<br>and 3 more |
| SHA-224 | [source/common/crypto/utility_impl.cc:160](https://github.com/envoyproxy/envoy/blob/b2d89e0ae53916f28770771fbdd49c5c99c5c5a2/source/common/crypto/utility_impl.cc#L160) |
| SHA-256 | [bazel/get_workspace_status:52](https://github.com/envoyproxy/envoy/blob/b2d89e0ae53916f28770771fbdd49c5c99c5c5a2/bazel/get_workspace_status#L52)<br>[bazel/get_workspace_status:54](https://github.com/envoyproxy/envoy/blob/b2d89e0ae53916f28770771fbdd49c5c99c5c5a2/bazel/get_workspace_status#L54)<br>[bazel/get_workspace_status:55](https://github.com/envoyproxy/envoy/blob/b2d89e0ae53916f28770771fbdd49c5c99c5c5a2/bazel/get_workspace_status#L55)<br>and 36 more |
| SHA-384 | [compat/openssl/source/SSL_get_signature_algorithm_digest.cc:14](https://github.com/envoyproxy/envoy/blob/b2d89e0ae53916f28770771fbdd49c5c99c5c5a2/compat/openssl/source/SSL_get_signature_algorithm_digest.cc#L14)<br>[compat/openssl/source/SSL_get_signature_algorithm_digest.cc:22](https://github.com/envoyproxy/envoy/blob/b2d89e0ae53916f28770771fbdd49c5c99c5c5a2/compat/openssl/source/SSL_get_signature_algorithm_digest.cc#L22)<br>[compat/openssl/source/SSL_get_signature_algorithm_digest.cc:28](https://github.com/envoyproxy/envoy/blob/b2d89e0ae53916f28770771fbdd49c5c99c5c5a2/compat/openssl/source/SSL_get_signature_algorithm_digest.cc#L28)<br>and 4 more |
| SHA-512 | [compat/openssl/source/SSL_get_signature_algorithm_digest.cc:16](https://github.com/envoyproxy/envoy/blob/b2d89e0ae53916f28770771fbdd49c5c99c5c5a2/compat/openssl/source/SSL_get_signature_algorithm_digest.cc#L16)<br>[compat/openssl/source/SSL_get_signature_algorithm_digest.cc:24](https://github.com/envoyproxy/envoy/blob/b2d89e0ae53916f28770771fbdd49c5c99c5c5a2/compat/openssl/source/SSL_get_signature_algorithm_digest.cc#L24)<br>[compat/openssl/source/SSL_get_signature_algorithm_digest.cc:30](https://github.com/envoyproxy/envoy/blob/b2d89e0ae53916f28770771fbdd49c5c99c5c5a2/compat/openssl/source/SSL_get_signature_algorithm_digest.cc#L30)<br>and 4 more |

## Chosen at run time

The list has the place of each of these calls. Most often the algorithm comes from a variable, a setting or a key. In the file they stand under "Unknown (chosen at run time)".

| Call | Where |
|---|---|
| `EVP_DigestVerifyInit` | [source/common/crypto/utility_impl.cc:63](https://github.com/envoyproxy/envoy/blob/b2d89e0ae53916f28770771fbdd49c5c99c5c5a2/source/common/crypto/utility_impl.cc#L63) |
| `EVP_DigestSignInit` | [source/common/crypto/utility_impl.cc:94](https://github.com/envoyproxy/envoy/blob/b2d89e0ae53916f28770771fbdd49c5c99c5c5a2/source/common/crypto/utility_impl.cc#L94) |
| `EVP_DigestVerifyInit` | [source/common/jwt/verify.cc:41](https://github.com/envoyproxy/envoy/blob/b2d89e0ae53916f28770771fbdd49c5c99c5c5a2/source/common/jwt/verify.cc#L41) |
| `EVP_DigestVerifyInit` | [source/common/jwt/verify.cc:72](https://github.com/envoyproxy/envoy/blob/b2d89e0ae53916f28770771fbdd49c5c99c5c5a2/source/common/jwt/verify.cc#L72) |

## TLS settings

| Protocol | Set in | Where |
|---|---|---|
| TLS | C++ program | [compat/openssl/source/SSL_CTX_set1_groups_list.cc:5](https://github.com/envoyproxy/envoy/blob/b2d89e0ae53916f28770771fbdd49c5c99c5c5a2/compat/openssl/source/SSL_CTX_set1_groups_list.cc#L5) |
| TLS | C++ program | [source/common/tls/context_impl.cc:184](https://github.com/envoyproxy/envoy/blob/b2d89e0ae53916f28770771fbdd49c5c99c5c5a2/source/common/tls/context_impl.cc#L184) |
| TLS | C++ program | [source/common/tls/ssl_handshaker.cc:27](https://github.com/envoyproxy/envoy/blob/b2d89e0ae53916f28770771fbdd49c5c99c5c5a2/source/common/tls/ssl_handshaker.cc#L27) |
| TLS | C++ program | [source/common/tls/utility.cc:720](https://github.com/envoyproxy/envoy/blob/b2d89e0ae53916f28770771fbdd49c5c99c5c5a2/source/common/tls/utility.cc#L720) |
| TLS 1.0, 1.1, 1.2 and 1.3 | C++ program | [source/extensions/filters/listener/tls_inspector/tls_inspector.cc:78](https://github.com/envoyproxy/envoy/blob/b2d89e0ae53916f28770771fbdd49c5c99c5c5a2/source/extensions/filters/listener/tls_inspector/tls_inspector.cc#L78) |
| TLS 1.2 and 1.3 | Envoy | [configs/envoy-tap-config.yaml:69](https://github.com/envoyproxy/envoy/blob/b2d89e0ae53916f28770771fbdd49c5c99c5c5a2/configs/envoy-tap-config.yaml#L69) |

## Libraries of cryptography

| Library | Version | Where |
|---|---|---|
| chacha20 | 0.10.0 | [Cargo.lock:113](https://github.com/envoyproxy/envoy/blob/b2d89e0ae53916f28770771fbdd49c5c99c5c5a2/Cargo.lock#L113) |
| pyca/cryptography | 50.0.0 | [tools/base/requirements.txt:417](https://github.com/envoyproxy/envoy/blob/b2d89e0ae53916f28770771fbdd49c5c99c5c5a2/tools/base/requirements.txt#L417) |
| PyJWT | 2.15.1 | [tools/base/requirements.txt:1218](https://github.com/envoyproxy/envoy/blob/b2d89e0ae53916f28770771fbdd49c5c99c5c5a2/tools/base/requirements.txt#L1218) |
| PyNaCl | 1.6.2 | [tools/base/requirements.txt:1245](https://github.com/envoyproxy/envoy/blob/b2d89e0ae53916f28770771fbdd49c5c99c5c5a2/tools/base/requirements.txt#L1245) |
| pyOpenSSL | 26.4.0 | [tools/base/requirements.txt:1252](https://github.com/envoyproxy/envoy/blob/b2d89e0ae53916f28770771fbdd49c5c99c5c5a2/tools/base/requirements.txt#L1252) |
| python-gnupg | 0.5.6 | [tools/base/requirements.txt:1262](https://github.com/envoyproxy/envoy/blob/b2d89e0ae53916f28770771fbdd49c5c99c5c5a2/tools/base/requirements.txt#L1262) |
| ring | 0.17.14 | [Cargo.lock:1085](https://github.com/envoyproxy/envoy/blob/b2d89e0ae53916f28770771fbdd49c5c99c5c5a2/Cargo.lock#L1085) |
| rustls | 0.23.45 | [Cargo.lock:1114](https://github.com/envoyproxy/envoy/blob/b2d89e0ae53916f28770771fbdd49c5c99c5c5a2/Cargo.lock#L1114) |
| rustls-webpki | 0.103.16 | [Cargo.lock:1138](https://github.com/envoyproxy/envoy/blob/b2d89e0ae53916f28770771fbdd49c5c99c5c5a2/Cargo.lock#L1138) |

See [about these files](../../../README.md#about-these-files).
