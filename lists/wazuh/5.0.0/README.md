# Wazuh 5.0.0

The cryptography in the source of [Wazuh](https://github.com/wazuh/wazuh) 5.0.0, listed with [qnsqy-cbom](https://github.com/quantumsequrity/qnsqy-cbom) 1.2.0 on 30 December 2026.

**[wazuh.cbom.json](wazuh.cbom.json)** is the list as a CycloneDX 1.7 file. The tables below leave out tests, benchmarks, examples, documentation, the rules for checking other systems and the folder `.github`. The file has these places too, and also 1 certificate, 1 public key and `Unknown (PEM block CERTIFICATE not read)`, which the tables do not show. The scan did not read `packages/**/cacert.pem`.

Make it yourself:

```
git clone --depth 1 --branch v5.0.0 https://github.com/wazuh/wazuh
npx qnsqy-cbom scan wazuh --ignore 'packages/**/cacert.pem' --target-name Wazuh --target-version 5.0.0 --output wazuh.cbom.json
```

## Algorithms

| Algorithm | Where |
|---|---|
| AES-128-CBC | [framework/wazuh/core/cluster/common.py:524](https://github.com/wazuh/wazuh/blob/d474bba8f861e9f290fb032625ef4ad96898525a/framework/wazuh/core/cluster/common.py#L524) |
| AES-256-CBC | [src/shared/os_crypto/aes/aes_op.c:48](https://github.com/wazuh/wazuh/blob/d474bba8f861e9f290fb032625ef4ad96898525a/src/shared/os_crypto/aes/aes_op.c#L48)<br>[src/shared/os_crypto/aes/aes_op.c:81](https://github.com/wazuh/wazuh/blob/d474bba8f861e9f290fb032625ef4ad96898525a/src/shared/os_crypto/aes/aes_op.c#L81) |
| BLAKE2b-128 | [api/api/authentication.py:616](https://github.com/wazuh/wazuh/blob/d474bba8f861e9f290fb032625ef4ad96898525a/api/api/authentication.py#L616)<br>[api/api/middlewares.py:405](https://github.com/wazuh/wazuh/blob/d474bba8f861e9f290fb032625ef4ad96898525a/api/api/middlewares.py#L405) |
| BLAKE2b-512 | [framework/wazuh/core/utils.py:715](https://github.com/wazuh/wazuh/blob/d474bba8f861e9f290fb032625ef4ad96898525a/framework/wazuh/core/utils.py#L715) |
| Blowfish | [src/shared/os_crypto/blowfish/bf_op.c:34](https://github.com/wazuh/wazuh/blob/d474bba8f861e9f290fb032625ef4ad96898525a/src/shared/os_crypto/blowfish/bf_op.c#L34) |
| Blowfish-CBC | [src/shared/os_crypto/blowfish/bf_op.c:36](https://github.com/wazuh/wazuh/blob/d474bba8f861e9f290fb032625ef4ad96898525a/src/shared/os_crypto/blowfish/bf_op.c#L36) |
| EC-P-256 | [src/init/credentials/wazuh-manager-resolve-credentials.py:1274](https://github.com/wazuh/wazuh/blob/d474bba8f861e9f290fb032625ef4ad96898525a/src/init/credentials/wazuh-manager-resolve-credentials.py#L1274) |
| EC-P-384 | [src/init/credentials/wazuh-manager-resolve-credentials.py:1274](https://github.com/wazuh/wazuh/blob/d474bba8f861e9f290fb032625ef4ad96898525a/src/init/credentials/wazuh-manager-resolve-credentials.py#L1274) |
| EC-P-521 | [api/api/authentication.py:498](https://github.com/wazuh/wazuh/blob/d474bba8f861e9f290fb032625ef4ad96898525a/api/api/authentication.py#L498)<br>[src/init/credentials/wazuh-manager-resolve-credentials.py:1274](https://github.com/wazuh/wazuh/blob/d474bba8f861e9f290fb032625ef4ad96898525a/src/init/credentials/wazuh-manager-resolve-credentials.py#L1274) |
| ECDSA-P-521-SHA-512 | [api/api/authentication.py:620](https://github.com/wazuh/wazuh/blob/d474bba8f861e9f290fb032625ef4ad96898525a/api/api/authentication.py#L620)<br>[api/api/authentication.py:738](https://github.com/wazuh/wazuh/blob/d474bba8f861e9f290fb032625ef4ad96898525a/api/api/authentication.py#L738) |
| Ed25519 | [src/init/credentials/wazuh-manager-resolve-credentials.py:1283](https://github.com/wazuh/wazuh/blob/d474bba8f861e9f290fb032625ef4ad96898525a/src/init/credentials/wazuh-manager-resolve-credentials.py#L1283) |
| Ed448 | [src/init/credentials/wazuh-manager-resolve-credentials.py:1283](https://github.com/wazuh/wazuh/blob/d474bba8f861e9f290fb032625ef4ad96898525a/src/init/credentials/wazuh-manager-resolve-credentials.py#L1283) |
| HKDF | [src/shared/src/enrollment_token.c:815](https://github.com/wazuh/wazuh/blob/d474bba8f861e9f290fb032625ef4ad96898525a/src/shared/src/enrollment_token.c#L815)<br>[src/shared_modules/utils/jwt/enrollKeyDerivation.hpp:78](https://github.com/wazuh/wazuh/blob/d474bba8f861e9f290fb032625ef4ad96898525a/src/shared_modules/utils/jwt/enrollKeyDerivation.hpp#L78) |
| HKDF-SHA-256 | [framework/wazuh/core/cluster/common.py:522](https://github.com/wazuh/wazuh/blob/d474bba8f861e9f290fb032625ef4ad96898525a/framework/wazuh/core/cluster/common.py#L522) |
| HMAC | [src/shared/os_crypto/hmac/hmac.c:33](https://github.com/wazuh/wazuh/blob/d474bba8f861e9f290fb032625ef4ad96898525a/src/shared/os_crypto/hmac/hmac.c#L33)<br>[src/shared/os_crypto/hmac/hmac.c:107](https://github.com/wazuh/wazuh/blob/d474bba8f861e9f290fb032625ef4ad96898525a/src/shared/os_crypto/hmac/hmac.c#L107) |
| HMAC-SHA-256 | [framework/wazuh/core/cluster/common.py:524](https://github.com/wazuh/wazuh/blob/d474bba8f861e9f290fb032625ef4ad96898525a/framework/wazuh/core/cluster/common.py#L524)<br>[src/remoted/remoted_module/tools/auth_class_matrix.py:81](https://github.com/wazuh/wazuh/blob/d474bba8f861e9f290fb032625ef4ad96898525a/src/remoted/remoted_module/tools/auth_class_matrix.py#L81)<br>[src/remoted/remoted_module/tools/auth_class_matrix.py:84](https://github.com/wazuh/wazuh/blob/d474bba8f861e9f290fb032625ef4ad96898525a/src/remoted/remoted_module/tools/auth_class_matrix.py#L84)<br>and 9 more |
| MD5 | [framework/wazuh/core/utils.py:707](https://github.com/wazuh/wazuh/blob/d474bba8f861e9f290fb032625ef4ad96898525a/framework/wazuh/core/utils.py#L707)<br>[src/engine/source/base/include/base/utils/hash.hpp:39](https://github.com/wazuh/wazuh/blob/d474bba8f861e9f290fb032625ef4ad96898525a/src/engine/source/base/include/base/utils/hash.hpp#L39)<br>[src/engine/standalone/generate_package.sh:67](https://github.com/wazuh/wazuh/blob/d474bba8f861e9f290fb032625ef4ad96898525a/src/engine/standalone/generate_package.sh#L67)<br>and 11 more |
| RSA-2048 | [etc/wpk_root.pem:1](https://github.com/wazuh/wazuh/blob/d474bba8f861e9f290fb032625ef4ad96898525a/etc/wpk_root.pem#L1)<br>[api/tools/env/certs-generator/generate_certs.sh:34](https://github.com/wazuh/wazuh/blob/d474bba8f861e9f290fb032625ef4ad96898525a/api/tools/env/certs-generator/generate_certs.sh#L34)<br>[src/init/credentials/wazuh-manager-resolve-credentials.py:1376](https://github.com/wazuh/wazuh/blob/d474bba8f861e9f290fb032625ef4ad96898525a/src/init/credentials/wazuh-manager-resolve-credentials.py#L1376)<br>and 8 more |
| RSA-PKCS1-1.5-SHA-256 | [packages/wpk/wpkpack.py:75](https://github.com/wazuh/wazuh/blob/d474bba8f861e9f290fb032625ef4ad96898525a/packages/wpk/wpkpack.py#L75)<br>[tools/agent-upgrade/wpkpack.py:75](https://github.com/wazuh/wazuh/blob/d474bba8f861e9f290fb032625ef4ad96898525a/tools/agent-upgrade/wpkpack.py#L75) |
| RSA-PKCS1-1.5-SHA-256-2048 | [etc/wpk_root.pem:1](https://github.com/wazuh/wazuh/blob/d474bba8f861e9f290fb032625ef4ad96898525a/etc/wpk_root.pem#L1) |
| SHA-1 | [src/client-agent/https_client/src/digest.cpp:63](https://github.com/wazuh/wazuh/blob/d474bba8f861e9f290fb032625ef4ad96898525a/src/client-agent/https_client/src/digest.cpp#L63)<br>[src/client-agent/https_client/src/digest.cpp:126](https://github.com/wazuh/wazuh/blob/d474bba8f861e9f290fb032625ef4ad96898525a/src/client-agent/https_client/src/digest.cpp#L126)<br>[src/engine/source/base/include/base/utils/hash.hpp:86](https://github.com/wazuh/wazuh/blob/d474bba8f861e9f290fb032625ef4ad96898525a/src/engine/source/base/include/base/utils/hash.hpp#L86)<br>and 10 more |
| SHA-256 | [api/tools/env/certs-generator/generate_certs.sh:34](https://github.com/wazuh/wazuh/blob/d474bba8f861e9f290fb032625ef4ad96898525a/api/tools/env/certs-generator/generate_certs.sh#L34)<br>[api/tools/env/certs-generator/generate_certs.sh:37](https://github.com/wazuh/wazuh/blob/d474bba8f861e9f290fb032625ef4ad96898525a/api/tools/env/certs-generator/generate_certs.sh#L37)<br>[framework/cpython/compile.sh:77](https://github.com/wazuh/wazuh/blob/d474bba8f861e9f290fb032625ef4ad96898525a/framework/cpython/compile.sh#L77)<br>and 50 more |
| SHA-512 | [packages/build.sh:61](https://github.com/wazuh/wazuh/blob/d474bba8f861e9f290fb032625ef4ad96898525a/packages/build.sh#L61)<br>[packages/debs/utils/helper_function.sh:78](https://github.com/wazuh/wazuh/blob/d474bba8f861e9f290fb032625ef4ad96898525a/packages/debs/utils/helper_function.sh#L78)<br>[packages/debs/utils/helper_function.sh:79](https://github.com/wazuh/wazuh/blob/d474bba8f861e9f290fb032625ef4ad96898525a/packages/debs/utils/helper_function.sh#L79)<br>and 7 more |

## Chosen at run time

The list has the place of each of these calls. Most often the algorithm comes from a variable, a setting or a key. In the file they stand under "Unknown (chosen at run time)".

| Call | Where |
|---|---|
| `jwt.decode` | [api/api/middlewares.py:376](https://github.com/wazuh/wazuh/blob/d474bba8f861e9f290fb032625ef4ad96898525a/api/api/middlewares.py#L376) |
| `hashlib.new` | [framework/wazuh/core/utils.py:728](https://github.com/wazuh/wazuh/blob/d474bba8f861e9f290fb032625ef4ad96898525a/framework/wazuh/core/utils.py#L728) |

## TLS settings

| Protocol | Set in | Where |
|---|---|---|
| TLS | code | [api/scripts/wazuh_manager_apid.py:127](https://github.com/wazuh/wazuh/blob/d474bba8f861e9f290fb032625ef4ad96898525a/api/scripts/wazuh_manager_apid.py#L127)<br>[api/scripts/wazuh_manager_apid.py:542](https://github.com/wazuh/wazuh/blob/d474bba8f861e9f290fb032625ef4ad96898525a/api/scripts/wazuh_manager_apid.py#L542)<br>[framework/wazuh/core/indexer/indexer.py:129](https://github.com/wazuh/wazuh/blob/d474bba8f861e9f290fb032625ef4ad96898525a/framework/wazuh/core/indexer/indexer.py#L129)<br>and 1 more |
| TLS 1.3 | C program | [src/shared/src/ssl_op.c:114](https://github.com/wazuh/wazuh/blob/d474bba8f861e9f290fb032625ef4ad96898525a/src/shared/src/ssl_op.c#L114) |
| TLS 1.3 | C++ program | [src/remoted/remoted_module/src/http_server/RestinioHttpServer.cpp:835](https://github.com/wazuh/wazuh/blob/d474bba8f861e9f290fb032625ef4ad96898525a/src/remoted/remoted_module/src/http_server/RestinioHttpServer.cpp#L835) |
| TLS 1.3 | nginx | [src/remoted/remoted_module/tools/load_balancer/base/nginx/nginx.conf:79](https://github.com/wazuh/wazuh/blob/d474bba8f861e9f290fb032625ef4ad96898525a/src/remoted/remoted_module/tools/load_balancer/base/nginx/nginx.conf#L79) |
| TLS 1.3 | nginx (connection to the upstream) | [src/remoted/remoted_module/tools/load_balancer/base/nginx/nginx.conf:94](https://github.com/wazuh/wazuh/blob/d474bba8f861e9f290fb032625ef4ad96898525a/src/remoted/remoted_module/tools/load_balancer/base/nginx/nginx.conf#L94) |
| TLS 1.3 | shell script | [src/init/pkg_installer.sh:298](https://github.com/wazuh/wazuh/blob/d474bba8f861e9f290fb032625ef4ad96898525a/src/init/pkg_installer.sh#L298) |

## Libraries of cryptography

| Library | Version | Where |
|---|---|---|
| pyca/cryptography | 50.0.1 | [framework/requirements.txt:15](https://github.com/wazuh/wazuh/blob/d474bba8f861e9f290fb032625ef4ad96898525a/framework/requirements.txt#L15) |
| PyJWT | 2.15.0 | [framework/requirements.txt:38](https://github.com/wazuh/wazuh/blob/d474bba8f861e9f290fb032625ef4ad96898525a/framework/requirements.txt#L38) |

See [about these files](../../../README.md#about-these-files).
