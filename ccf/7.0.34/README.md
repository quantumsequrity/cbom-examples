# CCF 7.0.34

The cryptography in the package `ccf_devel_7.0.34_x86_64.rpm` of [CCF](https://github.com/microsoft/CCF), the Confidential Consortium Framework (SHA-256 `e7acf7d07fef462aedf6f615c7a9e04316523b42676ceccc66e1991b772c6553`), listed with [qnsqy-cbom](https://github.com/quantumsequrity/qnsqy-cbom) 1.2.0 on 30 December 2026.

**[ccf.cbom.json](ccf.cbom.json)** is the list as a CycloneDX 1.7 file.

Make it yourself:

```
curl -LO https://github.com/microsoft/CCF/releases/download/ccf-7.0.34/ccf_devel_7.0.34_x86_64.rpm
npx qnsqy-cbom scan ccf_devel_7.0.34_x86_64.rpm --deep --target-name CCF --target-version 7.0.34 --output ccf.cbom.json
```

## What changed since 7.0.13

| | Before | Now |
|---|---|---|
| RSA-2048, now RSA-3072 | `opt/ccf/bin/keygenerator.sh`, line 89 | `opt/ccf/bin/keygenerator.sh`, line 89 |
| pyca/cryptography | not in the list | &#62;= 49, &#60; 51 (asked for) |

30 entries are in both versions, but not in the same files. Tests are left out here. The whole comparison:

```
npx qnsqy-cbom diff ../7.0.13/ccf.cbom.json ccf.cbom.json
```

## Algorithms

| Algorithm | Where |
|---|---|
| AES-128-GCM | `opt/ccf/include/ccf/_private/node/node_tls.h`, line 103<br>`opt/ccf/include/ccf/_private/tls/openssl_connection_engine.h`, line 865<br>`opt/ccf/include/ccf/_private/tls/openssl_server.h`, line 225<br>and 4 more |
| AES-128-KWP | `opt/ccf/bin/js_generic` (EVP_aes_128_wrap_pad)<br>`opt/ccf/bin/verify_uvm_attestation_and_endorsements` (EVP_aes_128_wrap_pad)<br>`opt/ccf/lib/libccfcrypto.a` (EVP_aes_128_wrap_pad) |
| AES-192-GCM | `opt/ccf/bin/js_generic` (EVP_aes_192_gcm)<br>`opt/ccf/bin/verify_uvm_attestation_and_endorsements` (EVP_aes_192_gcm)<br>`opt/ccf/lib/libccfcrypto.a` (EVP_aes_192_gcm) |
| AES-192-KWP | `opt/ccf/bin/js_generic` (EVP_aes_192_wrap_pad)<br>`opt/ccf/bin/verify_uvm_attestation_and_endorsements` (EVP_aes_192_wrap_pad)<br>`opt/ccf/lib/libccfcrypto.a` (EVP_aes_192_wrap_pad) |
| AES-256-GCM | `opt/ccf/include/ccf/_private/node/node_tls.h`, line 103<br>`opt/ccf/include/ccf/_private/tls/openssl_connection_engine.h`, line 865<br>`opt/ccf/include/ccf/_private/tls/openssl_server.h`, line 225<br>and 4 more |
| AES-256-KWP | `opt/ccf/bin/js_generic` (EVP_aes_256_wrap_pad)<br>`opt/ccf/bin/verify_uvm_attestation_and_endorsements` (EVP_aes_256_wrap_pad)<br>`opt/ccf/lib/libccfcrypto.a` (EVP_aes_256_wrap_pad) |
| AES-KWP | `opt/ccf/bin/infra/crypto.py`, line 213 |
| EC | `opt/ccf/bin/infra/crypto.py`, line 93<br>`opt/ccf/bin/infra/crypto.py`, line 555 |
| EC-P-256 | `opt/ccf/bin/infra/crypto.py`, line 92<br>`opt/ccf/bin/infra/crypto.py`, line 419<br>`opt/ccf/bin/infra/crypto.py`, line 461<br>and 2 more |
| EC-P-384 | `opt/ccf/bin/verify_attestation!/embedded-pem-at-1738338`<br>`opt/ccf/bin/verify_attestation!/embedded-pem-at-1747196`<br>`opt/ccf/bin/verify_attestation!/embedded-pem-at-1758415`<br>and 1 more |
| EC-P-521 | `opt/ccf/bin/infra/crypto.py`, line 546 |
| ECDHE | `opt/ccf/include/ccf/_private/tls/openssl_server.h`, line 225 |
| ECDHE-P-256 | `opt/ccf/include/ccf/_private/node/node_tls.h`, line 107<br>`opt/ccf/include/ccf/_private/tls/openssl_server.h`, line 249 |
| ECDHE-P-384 | `opt/ccf/include/ccf/_private/node/node_tls.h`, line 107<br>`opt/ccf/include/ccf/_private/tls/openssl_server.h`, line 249 |
| ECDHE-P-521 | `opt/ccf/include/ccf/_private/node/node_tls.h`, line 107<br>`opt/ccf/include/ccf/_private/tls/openssl_server.h`, line 249 |
| ECDSA | `opt/ccf/include/ccf/_private/tls/openssl_server.h`, line 225<br>`opt/ccf/bin/infra/clients.py`, line 104<br>`opt/ccf/bin/infra/crypto.py`, line 62 |
| ECDSA-SHA-256 | `opt/ccf/bin/infra/crypto.py`, line 251<br>`opt/ccf/bin/infra/crypto.py`, line 305 |
| Ed25519 | `opt/ccf/bin/infra/crypto.py`, line 109 |
| HKDF | `opt/ccf/bin/js_generic` (EVP_PKEY_CTX_add1_hkdf_info)<br>`opt/ccf/bin/verify_uvm_attestation_and_endorsements` (EVP_PKEY_CTX_add1_hkdf_info)<br>`opt/ccf/lib/libccfcrypto.a` (EVP_PKEY_CTX_add1_hkdf_info) |
| HMAC | `opt/ccf/bin/js_generic`<br>`opt/ccf/bin/verify_uvm_attestation_and_endorsements`<br>`opt/ccf/lib/libccfcrypto.a` |
| ML-KEM-1024 | `opt/ccf/include/ccf/_private/node/node_tls.h`, line 106<br>`opt/ccf/include/ccf/_private/tls/openssl_server.h`, line 248 |
| ML-KEM-768 | `opt/ccf/include/ccf/_private/node/node_tls.h`, line 106<br>`opt/ccf/include/ccf/_private/tls/openssl_server.h`, line 248 |
| RSA | `opt/ccf/bin/infra/crypto.py`, line 77<br>`opt/ccf/bin/js_generic` (EVP_PKEY_CTX_set_rsa_keygen_bits)<br>`opt/ccf/lib/libccfcrypto.a` (EVP_PKEY_CTX_set_rsa_keygen_bits) |
| RSA-3072 | `opt/ccf/bin/keygenerator.sh`, line 89 |
| RSA-4096 | `opt/ccf/bin/js_generic!/embedded-pem-at-8430156`<br>`opt/ccf/bin/js_generic!/embedded-pem-at-8431035`<br>`opt/ccf/bin/js_generic!/embedded-pem-at-8431914`<br>and 54 more |
| RSA-OAEP | `opt/ccf/bin/js_generic` (EVP_PKEY_CTX_set_rsa_oaep_md)<br>`opt/ccf/bin/verify_attestation` (EVP_PKEY_CTX_set_rsa_oaep_md)<br>`opt/ccf/bin/verify_uvm_attestation_and_endorsements` (EVP_PKEY_CTX_set_rsa_oaep_md)<br>and 1 more |
| RSA-OAEP-SHA-256 | `opt/ccf/bin/infra/crypto.py`, line 201<br>`opt/ccf/bin/submit_recovery_share.sh`, line 89 |
| RSA-PKCS1-1.5 | `opt/ccf/include/ccf/_private/tls/openssl_server.h`, line 225 |
| RSA-PSS | `opt/ccf/bin/js_generic` (EVP_PKEY_CTX_set_rsa_pss_saltlen)<br>`opt/ccf/bin/verify_attestation` (EVP_PKEY_CTX_set_rsa_pss_saltlen)<br>`opt/ccf/bin/verify_uvm_attestation_and_endorsements` (EVP_PKEY_CTX_set_rsa_pss_saltlen)<br>and 2 more |
| RSA-PSS-SHA-256 | `opt/ccf/bin/infra/crypto.py`, line 239<br>`opt/ccf/bin/infra/crypto.py`, line 286 |
| RSA-PSS-SHA-384 | `opt/ccf/bin/verify_attestation!/embedded-pem-at-1738338`<br>`opt/ccf/bin/verify_attestation!/embedded-pem-at-1740225`<br>`opt/ccf/bin/verify_attestation!/embedded-pem-at-1747196`<br>and 3 more |
| RSA-PSS-SHA-384-4096 | `opt/ccf/bin/js_generic!/embedded-pem-at-9180125`<br>`opt/ccf/bin/js_generic!/embedded-pem-at-9182402`<br>`opt/ccf/bin/js_generic!/embedded-pem-at-9184679`<br>and 12 more |
| SecP256r1MLKEM768 | `opt/ccf/include/ccf/_private/node/node_tls.h`, line 106<br>`opt/ccf/include/ccf/_private/tls/openssl_server.h`, line 248 |
| SecP384r1MLKEM1024 | `opt/ccf/include/ccf/_private/node/node_tls.h`, line 106<br>`opt/ccf/include/ccf/_private/tls/openssl_server.h`, line 248 |
| SHA-1 | `opt/ccf/include/ccf/_private/crypto/openssl/hash.h`, line 29<br>`opt/ccf/bin/js_generic` (EVP_sha1)<br>`opt/ccf/bin/verify_attestation` (EVP_sha1)<br>and 2 more |
| SHA-256 | `opt/ccf/bin/infra/basicperf_locustfile.py`, line 38<br>`opt/ccf/bin/infra/clients.py`, line 91<br>`opt/ccf/bin/infra/clients.py`, line 100<br>and 31 more |
| SHA-384 | `opt/ccf/bin/infra/clients.py`, line 100<br>`opt/ccf/include/3rdparty/didx509cpp/didx509cpp.h`, line 1582<br>`opt/ccf/include/ccf/_private/crypto/openssl/hash.h`, line 37<br>and 7 more |
| SHA-512 | `opt/ccf/include/3rdparty/didx509cpp/didx509cpp.h`, line 1590<br>`opt/ccf/include/ccf/_private/crypto/openssl/hash.h`, line 41<br>`opt/ccf/bin/js_generic` (EVP_sha512)<br>and 6 more |
| x25519 | `opt/ccf/include/ccf/_private/node/node_tls.h`, line 106<br>`opt/ccf/include/ccf/_private/tls/openssl_server.h`, line 248<br>`opt/ccf/bin/infra/crypto.py`, line 110 |
| X25519MLKEM768 | `opt/ccf/include/ccf/_private/node/node_tls.h`, line 106<br>`opt/ccf/include/ccf/_private/tls/openssl_server.h`, line 248 |

## Certificates

| Name | Key | Signed with | Valid until | Where |
|---|---|---|---|---|
| ARK-Genoa | RSA-4096 | RSA-PSS-SHA-384-4096 | 2047-01-26 | `opt/ccf/bin/js_generic!/embedded-pem-at-9182402`<br>`opt/ccf/bin/verify_attestation!/embedded-pem-at-1751400`<br>`opt/ccf/bin/verify_attestation!/embedded-pem-at-1870594`<br>and 2 more |
| ARK-Milan | RSA-4096 | RSA-PSS-SHA-384-4096 | 2045-10-22 | `opt/ccf/bin/js_generic!/embedded-pem-at-9180125`<br>`opt/ccf/bin/verify_attestation!/embedded-pem-at-1742550`<br>`opt/ccf/bin/verify_attestation!/embedded-pem-at-1868317`<br>and 2 more |
| ARK-Turin | RSA-4096 | RSA-PSS-SHA-384-4096 | 2048-05-15 | `opt/ccf/bin/js_generic!/embedded-pem-at-9184679`<br>`opt/ccf/bin/verify_attestation!/embedded-pem-at-1762541`<br>`opt/ccf/bin/verify_attestation!/embedded-pem-at-1872871`<br>and 2 more |
| SEV-Genoa | RSA-4096 | RSA-PSS-SHA-384 | 2047-10-31 | `opt/ccf/bin/verify_attestation!/embedded-pem-at-1749075` |
| SEV-Milan | RSA-4096 | RSA-PSS-SHA-384 | 2045-10-22 | `opt/ccf/bin/verify_attestation!/embedded-pem-at-1740225` |
| SEV-Turin | RSA-4096 | RSA-PSS-SHA-384 | 2048-05-15 | `opt/ccf/bin/verify_attestation!/embedded-pem-at-1760216` |
| SEV-VCEK | EC-P-384 | RSA-PSS-SHA-384 | 2032-01-28 | `opt/ccf/bin/verify_attestation!/embedded-pem-at-1738338` |
| SEV-VCEK | EC-P-384 | RSA-PSS-SHA-384 | 2032-02-09 | `opt/ccf/bin/verify_attestation!/embedded-pem-at-1747196` |
| SEV-VCEK | EC-P-384 | RSA-PSS-SHA-384 | 2032-11-30 | `opt/ccf/bin/verify_attestation!/embedded-pem-at-1758415` |

## TLS settings

| Protocol | Set in | Where |
|---|---|---|
| TLS | code | `opt/ccf/bin/infra/clients.py`, line 656<br>`opt/ccf/bin/infra/clients.py`, line 660<br>`opt/ccf/bin/infra/clients.py`, line 888<br>and 2 more |
| TLS 1.2 and 1.3 | C program | `opt/ccf/include/ccf/_private/tls/openssl_server.h`, line 200 |
| TLS 1.2 and 1.3 | shell script | `opt/ccf/bin/install_uv.sh`, line 23 |
| TLS 1.3 | C program | `opt/ccf/include/ccf/_private/node/node_tls.h`, line 100 |
| TLS 1.3 | C program | `opt/ccf/include/ccf/_private/tls/openssl_connection_engine.h`, line 862 |

## Libraries of cryptography

| Library | Version | Where |
|---|---|---|
| jwcrypto | &#62;= 1.5.6, &#60; 2 (asked for) | `opt/ccf/bin/requirements.txt`, line 14 |
| libcrypto.so.3 | 3 | `opt/ccf/bin/js_generic`<br>`opt/ccf/bin/verify_attestation`<br>`opt/ccf/bin/verify_uvm_attestation_and_endorsements` |
| libssl.so.3 | 3 | `opt/ccf/bin/js_generic`<br>`opt/ccf/bin/verify_attestation`<br>`opt/ccf/bin/verify_uvm_attestation_and_endorsements` |
| pyca/cryptography | &#62;= 49, &#60; 51 (asked for) | `opt/ccf/bin/requirements.txt`, line 21 |
| PyJWT | &#62;= 2.10.0, &#60; 3 (asked for) | `opt/ccf/bin/requirements.txt`, line 5 |

See [about these files](../../README.md#about-these-files).
