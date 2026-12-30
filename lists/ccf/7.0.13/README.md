# CCF 7.0.13

The cryptography in the package `ccf_devel_7.0.13_x86_64.rpm` of [CCF](https://github.com/microsoft/CCF), the Confidential Consortium Framework (SHA-256 `515e9e9da18f6c1ed6be71b14250268d8f8cdb29753b79b947fe2e55ce96e21d`), listed with [qnsqy-cbom](https://github.com/quantumsequrity/qnsqy-cbom) 1.2.0 on 29 December 2026.

**[ccf.cbom.json](ccf.cbom.json)** is the list as a CycloneDX 1.7 file. The tables below name what was found inside, libraries included. CCF may use only a part of it. The file also has `Unknown (chosen at run time)`, which the tables do not show.

Make it yourself:

```
curl -LO https://github.com/microsoft/CCF/releases/download/ccf-7.0.13/ccf_devel_7.0.13_x86_64.rpm
npx qnsqy-cbom scan ccf_devel_7.0.13_x86_64.rpm --deep --target-name CCF --target-version 7.0.13 --output ccf.cbom.json
```

## Algorithms

| Algorithm | Where |
|---|---|
| AES-128-GCM | `opt/ccf/include/ccf/_private/tls/context.h`, line 64<br>`opt/ccf/include/ccf/_private/tls/context.h`, line 72<br>`opt/ccf/bin/js_generic` (EVP_aes_128_gcm)<br>`opt/ccf/lib/libccfcrypto.a` (EVP_aes_128_gcm) |
| AES-128-KWP | `opt/ccf/bin/js_generic` (EVP_aes_128_wrap_pad)<br>`opt/ccf/lib/libccfcrypto.a` (EVP_aes_128_wrap_pad) |
| AES-192-GCM | `opt/ccf/bin/js_generic` (EVP_aes_192_gcm)<br>`opt/ccf/lib/libccfcrypto.a` (EVP_aes_192_gcm) |
| AES-192-KWP | `opt/ccf/bin/js_generic` (EVP_aes_192_wrap_pad)<br>`opt/ccf/lib/libccfcrypto.a` (EVP_aes_192_wrap_pad) |
| AES-256-GCM | `opt/ccf/include/ccf/_private/tls/context.h`, line 64<br>`opt/ccf/include/ccf/_private/tls/context.h`, line 72<br>`opt/ccf/bin/js_generic` (EVP_aes_256_gcm)<br>`opt/ccf/lib/libccfcrypto.a` (EVP_aes_256_gcm) |
| AES-256-KWP | `opt/ccf/bin/js_generic` (EVP_aes_256_wrap_pad)<br>`opt/ccf/lib/libccfcrypto.a` (EVP_aes_256_wrap_pad) |
| AES-KWP | `opt/ccf/bin/infra/crypto.py`, line 213 |
| EC | `opt/ccf/bin/infra/crypto.py`, line 93<br>`opt/ccf/bin/infra/crypto.py`, line 555 |
| EC-P-256 | `opt/ccf/bin/infra/crypto.py`, line 92<br>`opt/ccf/bin/infra/crypto.py`, line 419<br>`opt/ccf/bin/infra/crypto.py`, line 461<br>`opt/ccf/bin/infra/crypto.py`, line 544<br>`opt/ccf/bin/infra/jwt_issuer.py`, line 170 |
| EC-P-384 | `opt/ccf/bin/verify_attestation!/embedded-pem-at-1146754`<br>`opt/ccf/bin/verify_attestation!/embedded-pem-at-1155612`<br>`opt/ccf/bin/verify_attestation!/embedded-pem-at-1166831`<br>`opt/ccf/bin/infra/crypto.py`, line 545 |
| EC-P-521 | `opt/ccf/bin/infra/crypto.py`, line 546 |
| ECDHE | `opt/ccf/include/ccf/_private/tls/context.h`, line 64 |
| ECDHE-P-256 | `opt/ccf/include/ccf/_private/tls/context.h`, line 81 |
| ECDHE-P-384 | `opt/ccf/include/ccf/_private/tls/context.h`, line 81 |
| ECDHE-P-521 | `opt/ccf/include/ccf/_private/tls/context.h`, line 81 |
| ECDSA | `opt/ccf/include/ccf/_private/tls/context.h`, line 64<br>`opt/ccf/bin/infra/clients.py`, line 104<br>`opt/ccf/bin/infra/crypto.py`, line 62 |
| ECDSA-SHA-256 | `opt/ccf/bin/infra/crypto.py`, line 251<br>`opt/ccf/bin/infra/crypto.py`, line 305 |
| Ed25519 | `opt/ccf/bin/infra/crypto.py`, line 109 |
| HKDF | `opt/ccf/bin/js_generic` (EVP_PKEY_CTX_add1_hkdf_info)<br>`opt/ccf/bin/submit` (EVP_PKEY_CTX_add1_hkdf_info)<br>`opt/ccf/bin/verify_uvm_attestation_and_endorsements` (EVP_PKEY_CTX_add1_hkdf_info)<br>`opt/ccf/lib/libccfcrypto.a` (EVP_PKEY_CTX_add1_hkdf_info) |
| HMAC | `opt/ccf/bin/js_generic`<br>`opt/ccf/lib/libccfcrypto.a` |
| ML-KEM-1024 | `opt/ccf/include/ccf/_private/tls/context.h`, line 80 |
| ML-KEM-768 | `opt/ccf/include/ccf/_private/tls/context.h`, line 80 |
| RSA | `opt/ccf/bin/infra/crypto.py`, line 77<br>`opt/ccf/bin/js_generic` (EVP_PKEY_CTX_set_rsa_keygen_bits)<br>`opt/ccf/lib/libccfcrypto.a` (EVP_PKEY_CTX_set_rsa_keygen_bits) |
| RSA-2048 | `opt/ccf/bin/keygenerator.sh`, line 89 |
| RSA-4096 | `opt/ccf/bin/js_generic!/embedded-pem-at-7533041`<br>`opt/ccf/bin/js_generic!/embedded-pem-at-7533920`<br>`opt/ccf/bin/js_generic!/embedded-pem-at-7534799`<br>`opt/ccf/bin/verify_attestation!/embedded-pem-at-1141734`<br>`opt/ccf/bin/verify_attestation!/embedded-pem-at-1142613`<br>and 46 more |
| RSA-OAEP | `opt/ccf/bin/js_generic` (EVP_PKEY_CTX_set_rsa_oaep_md)<br>`opt/ccf/bin/submit` (EVP_PKEY_CTX_set_rsa_oaep_md)<br>`opt/ccf/bin/verify_attestation` (EVP_PKEY_CTX_set_rsa_oaep_md)<br>`opt/ccf/bin/verify_uvm_attestation_and_endorsements` (EVP_PKEY_CTX_set_rsa_oaep_md)<br>`opt/ccf/lib/libccfcrypto.a` (EVP_PKEY_CTX_set_rsa_oaep_md) |
| RSA-OAEP-SHA-256 | `opt/ccf/bin/infra/crypto.py`, line 201<br>`opt/ccf/bin/submit_recovery_share.sh`, line 89 |
| RSA-PKCS1-1.5 | `opt/ccf/include/ccf/_private/tls/context.h`, line 64 |
| RSA-PSS | `opt/ccf/bin/js_generic` (EVP_PKEY_CTX_set_rsa_pss_saltlen)<br>`opt/ccf/bin/submit` (EVP_PKEY_CTX_set_rsa_pss_saltlen)<br>`opt/ccf/bin/verify_attestation` (EVP_PKEY_CTX_set_rsa_pss_saltlen)<br>`opt/ccf/bin/verify_uvm_attestation_and_endorsements` (EVP_PKEY_CTX_set_rsa_pss_saltlen)<br>`opt/ccf/lib/libccf_rs.a` (EVP_PKEY_CTX_set_rsa_pss_saltlen)<br>and 1 more |
| RSA-PSS-SHA-256 | `opt/ccf/bin/infra/crypto.py`, line 239<br>`opt/ccf/bin/infra/crypto.py`, line 286 |
| RSA-PSS-SHA-384 | `opt/ccf/bin/verify_attestation!/embedded-pem-at-1146754`<br>`opt/ccf/bin/verify_attestation!/embedded-pem-at-1148641`<br>`opt/ccf/bin/verify_attestation!/embedded-pem-at-1155612`<br>`opt/ccf/bin/verify_attestation!/embedded-pem-at-1157491`<br>`opt/ccf/bin/verify_attestation!/embedded-pem-at-1166831`<br>and 1 more |
| RSA-PSS-SHA-384-4096 | `opt/ccf/bin/verify_attestation!/embedded-pem-at-1150966`<br>`opt/ccf/bin/verify_attestation!/embedded-pem-at-1159816`<br>`opt/ccf/bin/verify_attestation!/embedded-pem-at-1170957` |
| SecP256r1MLKEM768 | `opt/ccf/include/ccf/_private/tls/context.h`, line 80 |
| SecP384r1MLKEM1024 | `opt/ccf/include/ccf/_private/tls/context.h`, line 80 |
| SHA-1 | `opt/ccf/include/ccf/_private/crypto/openssl/hash.h`, line 26<br>`opt/ccf/bin/js_generic` (EVP_sha1)<br>`opt/ccf/bin/submit` (EVP_sha1)<br>`opt/ccf/bin/verify_attestation` (EVP_sha1)<br>`opt/ccf/bin/verify_uvm_attestation_and_endorsements` (EVP_sha1)<br>and 1 more |
| SHA-256 | `opt/ccf/bin/infra/basicperf.py`, line 70<br>`opt/ccf/bin/infra/basicperf.py`, line 111<br>`opt/ccf/bin/infra/basicperf_locustfile.py`, line 38<br>`opt/ccf/bin/infra/clients.py`, line 91<br>`opt/ccf/bin/infra/clients.py`, line 100<br>and 32 more |
| SHA-384 | `opt/ccf/bin/infra/clients.py`, line 100<br>`opt/ccf/include/3rdparty/didx509cpp/didx509cpp.h`, line 1285<br>`opt/ccf/include/ccf/_private/crypto/openssl/hash.h`, line 30<br>`opt/ccf/bin/js_generic` (EVP_sha384)<br>`opt/ccf/bin/submit` (EVP_sha384)<br>and 5 more |
| SHA-512 | `opt/ccf/include/3rdparty/didx509cpp/didx509cpp.h`, line 1293<br>`opt/ccf/include/ccf/_private/crypto/openssl/hash.h`, line 32<br>`opt/ccf/bin/js_generic` (EVP_sha512)<br>`opt/ccf/bin/submit` (EVP_sha512)<br>`opt/ccf/bin/verify_attestation` (EVP_sha512)<br>and 4 more |
| x25519 | `opt/ccf/include/ccf/_private/tls/context.h`, line 80<br>`opt/ccf/bin/infra/crypto.py`, line 110 |
| X25519MLKEM768 | `opt/ccf/include/ccf/_private/tls/context.h`, line 80 |

## Certificates

| Name | Key | Signed with | Valid until | Where |
|---|---|---|---|---|
| ARK-Genoa | RSA-4096 | RSA-PSS-SHA-384-4096 | 2047-01-26 | `opt/ccf/bin/verify_attestation!/embedded-pem-at-1159816` |
| ARK-Milan | RSA-4096 | RSA-PSS-SHA-384-4096 | 2045-10-22 | `opt/ccf/bin/verify_attestation!/embedded-pem-at-1150966` |
| ARK-Turin | RSA-4096 | RSA-PSS-SHA-384-4096 | 2048-05-15 | `opt/ccf/bin/verify_attestation!/embedded-pem-at-1170957` |
| SEV-Genoa | RSA-4096 | RSA-PSS-SHA-384 | 2047-10-31 | `opt/ccf/bin/verify_attestation!/embedded-pem-at-1157491` |
| SEV-Milan | RSA-4096 | RSA-PSS-SHA-384 | 2045-10-22 | `opt/ccf/bin/verify_attestation!/embedded-pem-at-1148641` |
| SEV-Turin | RSA-4096 | RSA-PSS-SHA-384 | 2048-05-15 | `opt/ccf/bin/verify_attestation!/embedded-pem-at-1168632` |
| SEV-VCEK | EC-P-384 | RSA-PSS-SHA-384 | 2032-01-28 | `opt/ccf/bin/verify_attestation!/embedded-pem-at-1146754` |
| SEV-VCEK | EC-P-384 | RSA-PSS-SHA-384 | 2032-02-09 | `opt/ccf/bin/verify_attestation!/embedded-pem-at-1155612` |
| SEV-VCEK | EC-P-384 | RSA-PSS-SHA-384 | 2032-11-30 | `opt/ccf/bin/verify_attestation!/embedded-pem-at-1166831` |

## TLS settings

| Protocol | Set in | Where |
|---|---|---|
| TLS | code | `opt/ccf/bin/infra/clients.py`, line 879<br>`opt/ccf/bin/infra/jwt_issuer.py`, line 108<br>`opt/ccf/bin/infra/locust_benchmark_support.py`, line 65 |
| TLS 1.2 and 1.3 | C program | `opt/ccf/include/ccf/_private/tls/context.h`, line 53 |
| TLS 1.2 and 1.3 | shell script | `opt/ccf/bin/install_uv.sh`, line 23 |

## Libraries of cryptography

| Library | Version | Where |
|---|---|---|
| jwcrypto | &#62;= 1.5.6, &#60; 2 (asked for) | `opt/ccf/bin/requirements.txt`, line 17 |
| libcrypto.so.3 | 3 | `opt/ccf/bin/js_generic`<br>`opt/ccf/bin/submit`<br>`opt/ccf/bin/verify_attestation`<br>`opt/ccf/bin/verify_uvm_attestation_and_endorsements` |
| libssl.so.3 | 3 | `opt/ccf/bin/js_generic`<br>`opt/ccf/bin/submit`<br>`opt/ccf/bin/verify_attestation`<br>`opt/ccf/bin/verify_uvm_attestation_and_endorsements` |
| PyJWT | &#62;= 2.10.0, &#60; 3 (asked for) | `opt/ccf/bin/requirements.txt`, line 5 |

See [about these files](../../../README.md#about-these-files).
