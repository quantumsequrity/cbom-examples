# ClickHouse 26.12.12.6-stable

The cryptography in the source of [ClickHouse](https://github.com/ClickHouse/ClickHouse) 26.12.12.6-stable, listed with [qnsqy-cbom](https://github.com/quantumsequrity/qnsqy-cbom) 1.2.0 on 31 December 2026.

**[clickhouse.cbom.json](clickhouse.cbom.json)** is the list as a CycloneDX 1.7 file. The tables below leave out tests, documentation and the folders `ci` and `utils`. The file has these places too, and also `Unknown (KECCAK-256)`, which the tables do not show.

Make it yourself:

```
git clone --depth 1 --branch v26.12.12.6-stable https://github.com/ClickHouse/ClickHouse
npx qnsqy-cbom scan ClickHouse --target-name ClickHouse --target-version 26.12.12.6-stable --output clickhouse.cbom.json
```

## What changed since 26.12.11.7-stable

No algorithm, library or setting is new, gone or of another version. What the tables below leave out is left out here, too. The whole comparison:

```
npx qnsqy-cbom diff ../26.12.11.7-stable/clickhouse.cbom.json clickhouse.cbom.json
```

## Algorithms

| Algorithm | Where |
|---|---|
| AES-128-CBC | [src/Core/Oracle/Authentication.cpp:48](https://github.com/ClickHouse/ClickHouse/blob/7d37b44fffdc5b7fafb18acd37bf6d60d7daca0c/src/Core/Oracle/Authentication.cpp#L48) |
| AES-128-CTR | [.claude/skills/share/pastila.py:101](https://github.com/ClickHouse/ClickHouse/blob/7d37b44fffdc5b7fafb18acd37bf6d60d7daca0c/.claude/skills/share/pastila.py#L101)<br>[src/IO/FileEncryptionCommon.cpp:38](https://github.com/ClickHouse/ClickHouse/blob/7d37b44fffdc5b7fafb18acd37bf6d60d7daca0c/src/IO/FileEncryptionCommon.cpp#L38) |
| AES-128-ECB | [src/IO/Archives/ZipEncryption.cpp:197](https://github.com/ClickHouse/ClickHouse/blob/7d37b44fffdc5b7fafb18acd37bf6d60d7daca0c/src/IO/Archives/ZipEncryption.cpp#L197) |
| AES-192-CBC | [src/Core/Oracle/Authentication.cpp:49](https://github.com/ClickHouse/ClickHouse/blob/7d37b44fffdc5b7fafb18acd37bf6d60d7daca0c/src/Core/Oracle/Authentication.cpp#L49) |
| AES-192-CTR | [src/IO/FileEncryptionCommon.cpp:39](https://github.com/ClickHouse/ClickHouse/blob/7d37b44fffdc5b7fafb18acd37bf6d60d7daca0c/src/IO/FileEncryptionCommon.cpp#L39) |
| AES-192-ECB | [src/IO/Archives/ZipEncryption.cpp:198](https://github.com/ClickHouse/ClickHouse/blob/7d37b44fffdc5b7fafb18acd37bf6d60d7daca0c/src/IO/Archives/ZipEncryption.cpp#L198) |
| AES-256-CBC | [src/Core/Oracle/Authentication.cpp:50](https://github.com/ClickHouse/ClickHouse/blob/7d37b44fffdc5b7fafb18acd37bf6d60d7daca0c/src/Core/Oracle/Authentication.cpp#L50) |
| AES-256-CTR | [src/IO/FileEncryptionCommon.cpp:40](https://github.com/ClickHouse/ClickHouse/blob/7d37b44fffdc5b7fafb18acd37bf6d60d7daca0c/src/IO/FileEncryptionCommon.cpp#L40) |
| AES-256-ECB | [src/IO/Archives/ZipEncryption.cpp:199](https://github.com/ClickHouse/ClickHouse/blob/7d37b44fffdc5b7fafb18acd37bf6d60d7daca0c/src/IO/Archives/ZipEncryption.cpp#L199) |
| AES-CTR | [.claude/skills/share/pastila.py:90](https://github.com/ClickHouse/ClickHouse/blob/7d37b44fffdc5b7fafb18acd37bf6d60d7daca0c/.claude/skills/share/pastila.py#L90) |
| Ed25519 | [src/Storages/NATS/NATSClient.cpp:233](https://github.com/ClickHouse/ClickHouse/blob/7d37b44fffdc5b7fafb18acd37bf6d60d7daca0c/src/Storages/NATS/NATSClient.cpp#L233) |
| FFDH-modp1024s160 | [base/poco/NetSSL_OpenSSL/src/Context.cpp:786](https://github.com/ClickHouse/ClickHouse/blob/7d37b44fffdc5b7fafb18acd37bf6d60d7daca0c/base/poco/NetSSL_OpenSSL/src/Context.cpp#L786) |
| HMAC | [src/Access/Common/OneTimePassword.cpp:163](https://github.com/ClickHouse/ClickHouse/blob/7d37b44fffdc5b7fafb18acd37bf6d60d7daca0c/src/Access/Common/OneTimePassword.cpp#L163)<br>[src/Common/OpenSSLHelpers.cpp:183](https://github.com/ClickHouse/ClickHouse/blob/7d37b44fffdc5b7fafb18acd37bf6d60d7daca0c/src/Common/OpenSSLHelpers.cpp#L183)<br>[src/Core/MongoDB/Authentication.cpp:120](https://github.com/ClickHouse/ClickHouse/blob/7d37b44fffdc5b7fafb18acd37bf6d60d7daca0c/src/Core/MongoDB/Authentication.cpp#L120)<br>and 3 more |
| MD4 | [src/Functions/FunctionsStringHashFixedString.cpp:93](https://github.com/ClickHouse/ClickHouse/blob/7d37b44fffdc5b7fafb18acd37bf6d60d7daca0c/src/Functions/FunctionsStringHashFixedString.cpp#L93) |
| MD5 | [src/Common/Crypto/OpenSSLInitializer.cpp:135](https://github.com/ClickHouse/ClickHouse/blob/7d37b44fffdc5b7fafb18acd37bf6d60d7daca0c/src/Common/Crypto/OpenSSLInitializer.cpp#L135)<br>[src/Common/LLVMCoverageMapping.cpp:31](https://github.com/ClickHouse/ClickHouse/blob/7d37b44fffdc5b7fafb18acd37bf6d60d7daca0c/src/Common/LLVMCoverageMapping.cpp#L31)<br>[src/Core/MongoDB/Authentication.cpp:342](https://github.com/ClickHouse/ClickHouse/blob/7d37b44fffdc5b7fafb18acd37bf6d60d7daca0c/src/Core/MongoDB/Authentication.cpp#L342)<br>and 2 more |
| PBKDF2 | [src/Common/OpenSSLHelpers.cpp:212](https://github.com/ClickHouse/ClickHouse/blob/7d37b44fffdc5b7fafb18acd37bf6d60d7daca0c/src/Common/OpenSSLHelpers.cpp#L212)<br>[src/Core/MongoDB/Authentication.cpp:128](https://github.com/ClickHouse/ClickHouse/blob/7d37b44fffdc5b7fafb18acd37bf6d60d7daca0c/src/Core/MongoDB/Authentication.cpp#L128)<br>[src/Storages/Kafka/Clients/SASLAuthentication.cpp:218](https://github.com/ClickHouse/ClickHouse/blob/7d37b44fffdc5b7fafb18acd37bf6d60d7daca0c/src/Storages/Kafka/Clients/SASLAuthentication.cpp#L218) |
| PBKDF2-SHA-1 | [src/IO/Archives/ZipEncryption.cpp:164](https://github.com/ClickHouse/ClickHouse/blob/7d37b44fffdc5b7fafb18acd37bf6d60d7daca0c/src/IO/Archives/ZipEncryption.cpp#L164) |
| PBKDF2-SHA-512 | [src/Core/Oracle/Authentication.cpp:143](https://github.com/ClickHouse/ClickHouse/blob/7d37b44fffdc5b7fafb18acd37bf6d60d7daca0c/src/Core/Oracle/Authentication.cpp#L143) |
| RIPEMD-160 | [src/Functions/FunctionsStringHashFixedString.cpp:155](https://github.com/ClickHouse/ClickHouse/blob/7d37b44fffdc5b7fafb18acd37bf6d60d7daca0c/src/Functions/FunctionsStringHashFixedString.cpp#L155) |
| RSA | [src/Common/Crypto/KeyPair.cpp:129](https://github.com/ClickHouse/ClickHouse/blob/7d37b44fffdc5b7fafb18acd37bf6d60d7daca0c/src/Common/Crypto/KeyPair.cpp#L129) |
| RSA-OAEP | [src/Common/mysqlxx/Authentication.cpp:107](https://github.com/ClickHouse/ClickHouse/blob/7d37b44fffdc5b7fafb18acd37bf6d60d7daca0c/src/Common/mysqlxx/Authentication.cpp#L107)<br>[src/Core/MySQL/Authentication.cpp:184](https://github.com/ClickHouse/ClickHouse/blob/7d37b44fffdc5b7fafb18acd37bf6d60d7daca0c/src/Core/MySQL/Authentication.cpp#L184) |
| SHA-1 | [src/Access/Authentication.cpp:50](https://github.com/ClickHouse/ClickHouse/blob/7d37b44fffdc5b7fafb18acd37bf6d60d7daca0c/src/Access/Authentication.cpp#L50)<br>[src/Common/OpenSSLHelpers.cpp:105](https://github.com/ClickHouse/ClickHouse/blob/7d37b44fffdc5b7fafb18acd37bf6d60d7daca0c/src/Common/OpenSSLHelpers.cpp#L105)<br>[src/Common/OpenSSLHelpers.cpp:112](https://github.com/ClickHouse/ClickHouse/blob/7d37b44fffdc5b7fafb18acd37bf6d60d7daca0c/src/Common/OpenSSLHelpers.cpp#L112)<br>and 8 more |
| SHA-224 | [src/Functions/FunctionsStringHashFixedString.cpp:108](https://github.com/ClickHouse/ClickHouse/blob/7d37b44fffdc5b7fafb18acd37bf6d60d7daca0c/src/Functions/FunctionsStringHashFixedString.cpp#L108) |
| SHA-256 | [.claude/tools/analyze-assembly.py:494](https://github.com/ClickHouse/ClickHouse/blob/7d37b44fffdc5b7fafb18acd37bf6d60d7daca0c/.claude/tools/analyze-assembly.py#L494)<br>[base/poco/NetSSL_OpenSSL/src/DistrustedCertificates.cpp:83](https://github.com/ClickHouse/ClickHouse/blob/7d37b44fffdc5b7fafb18acd37bf6d60d7daca0c/base/poco/NetSSL_OpenSSL/src/DistrustedCertificates.cpp#L83)<br>[docker/server/entrypoint.sh:156](https://github.com/ClickHouse/ClickHouse/blob/7d37b44fffdc5b7fafb18acd37bf6d60d7daca0c/docker/server/entrypoint.sh#L156)<br>and 13 more |
| SHA-384 | [src/Functions/FunctionsStringHashFixedString.cpp:122](https://github.com/ClickHouse/ClickHouse/blob/7d37b44fffdc5b7fafb18acd37bf6d60d7daca0c/src/Functions/FunctionsStringHashFixedString.cpp#L122) |
| SHA-512 | [docker/keeper/Dockerfile:87](https://github.com/ClickHouse/ClickHouse/blob/7d37b44fffdc5b7fafb18acd37bf6d60d7daca0c/docker/keeper/Dockerfile#L87)<br>[docker/server/Dockerfile.alpine:80](https://github.com/ClickHouse/ClickHouse/blob/7d37b44fffdc5b7fafb18acd37bf6d60d7daca0c/docker/server/Dockerfile.alpine#L80)<br>[packages/build:226](https://github.com/ClickHouse/ClickHouse/blob/7d37b44fffdc5b7fafb18acd37bf6d60d7daca0c/packages/build#L226)<br>and 3 more |
| SHA-512/256 | [src/Functions/FunctionsStringHashFixedString.cpp:144](https://github.com/ClickHouse/ClickHouse/blob/7d37b44fffdc5b7fafb18acd37bf6d60d7daca0c/src/Functions/FunctionsStringHashFixedString.cpp#L144) |

## Chosen at run time

The list has the place of each of these calls. Most often the algorithm comes from a variable, a setting or a key. In the file they stand under "Unknown (chosen at run time)".

| Call | Where |
|---|---|
| `EVP_CIPHER_fetch` | [src/Compression/CompressionCodecEncrypted.cpp:136](https://github.com/ClickHouse/ClickHouse/blob/7d37b44fffdc5b7fafb18acd37bf6d60d7daca0c/src/Compression/CompressionCodecEncrypted.cpp#L136) |
| `EVP_CIPHER_fetch` | [src/Compression/CompressionCodecEncrypted.cpp:193](https://github.com/ClickHouse/ClickHouse/blob/7d37b44fffdc5b7fafb18acd37bf6d60d7daca0c/src/Compression/CompressionCodecEncrypted.cpp#L193) |
| `EVP_CIPHER_fetch` | [src/Functions/FunctionsAES.cpp:47](https://github.com/ClickHouse/ClickHouse/blob/7d37b44fffdc5b7fafb18acd37bf6d60d7daca0c/src/Functions/FunctionsAES.cpp#L47) |
| `EVP_MD_fetch` | [src/Functions/HMAC.cpp:41](https://github.com/ClickHouse/ClickHouse/blob/7d37b44fffdc5b7fafb18acd37bf6d60d7daca0c/src/Functions/HMAC.cpp#L41) |
| `EVP_MD_fetch` | [src/Functions/HMAC.cpp:91](https://github.com/ClickHouse/ClickHouse/blob/7d37b44fffdc5b7fafb18acd37bf6d60d7daca0c/src/Functions/HMAC.cpp#L91) |

## TLS settings

| Protocol | Set in | Where |
|---|---|---|
| TLS | C++ program | [base/poco/NetSSL_OpenSSL/src/Context.cpp:499](https://github.com/ClickHouse/ClickHouse/blob/7d37b44fffdc5b7fafb18acd37bf6d60d7daca0c/base/poco/NetSSL_OpenSSL/src/Context.cpp#L499) |
| TLS | C++ program | [base/poco/NetSSL_OpenSSL/src/Context.cpp:657](https://github.com/ClickHouse/ClickHouse/blob/7d37b44fffdc5b7fafb18acd37bf6d60d7daca0c/base/poco/NetSSL_OpenSSL/src/Context.cpp#L657) |
| TLS | C++ program | [src/Common/mysqlxx/Transport.cpp:618](https://github.com/ClickHouse/ClickHouse/blob/7d37b44fffdc5b7fafb18acd37bf6d60d7daca0c/src/Common/mysqlxx/Transport.cpp#L618) |
| TLS 1.2 | C++ program | [src/Core/MSSQL/Connection.cpp:824](https://github.com/ClickHouse/ClickHouse/blob/7d37b44fffdc5b7fafb18acd37bf6d60d7daca0c/src/Core/MSSQL/Connection.cpp#L824) |
| TLS 1.2 and 1.3 | C++ program | [contrib/google-cloud-cpp-cmake/poco_rest_client.cc:294](https://github.com/ClickHouse/ClickHouse/blob/7d37b44fffdc5b7fafb18acd37bf6d60d7daca0c/contrib/google-cloud-cpp-cmake/poco_rest_client.cc#L294) |

## Libraries of cryptography

| Library | Version | Where |
|---|---|---|
| aes | 0.8.4 | [contrib/Cargo.lock:117](https://github.com/ClickHouse/ClickHouse/blob/7d37b44fffdc5b7fafb18acd37bf6d60d7daca0c/contrib/Cargo.lock#L117) |
| aes-gcm | 0.10.3 | [contrib/Cargo.lock:128](https://github.com/ClickHouse/ClickHouse/blob/7d37b44fffdc5b7fafb18acd37bf6d60d7daca0c/contrib/Cargo.lock#L128) |
| chacha20 | 0.10.2 | [contrib/Cargo.lock:963](https://github.com/ClickHouse/ClickHouse/blob/7d37b44fffdc5b7fafb18acd37bf6d60d7daca0c/contrib/Cargo.lock#L963) |
| ctr | 0.9.2 | [contrib/Cargo.lock:1601](https://github.com/ClickHouse/ClickHouse/blob/7d37b44fffdc5b7fafb18acd37bf6d60d7daca0c/contrib/Cargo.lock#L1601) |
| ghash | 0.5.1 | [contrib/Cargo.lock:2325](https://github.com/ClickHouse/ClickHouse/blob/7d37b44fffdc5b7fafb18acd37bf6d60d7daca0c/contrib/Cargo.lock#L2325) |
| md-5 | 0.11.0 | [contrib/Cargo.lock:3129](https://github.com/ClickHouse/ClickHouse/blob/7d37b44fffdc5b7fafb18acd37bf6d60d7daca0c/contrib/Cargo.lock#L3129) |
| native-tls | 0.2.18 | [contrib/Cargo.lock:3214](https://github.com/ClickHouse/ClickHouse/blob/7d37b44fffdc5b7fafb18acd37bf6d60d7daca0c/contrib/Cargo.lock#L3214) |
| openssl-sys | 0.9.118 | [contrib/Cargo.lock:3464](https://github.com/ClickHouse/ClickHouse/blob/7d37b44fffdc5b7fafb18acd37bf6d60d7daca0c/contrib/Cargo.lock#L3464) |
| polyval | 0.6.2 | [contrib/Cargo.lock:3756](https://github.com/ClickHouse/ClickHouse/blob/7d37b44fffdc5b7fafb18acd37bf6d60d7daca0c/contrib/Cargo.lock#L3756) |
| ring | 0.17.14 | [contrib/Cargo.lock:4344](https://github.com/ClickHouse/ClickHouse/blob/7d37b44fffdc5b7fafb18acd37bf6d60d7daca0c/contrib/Cargo.lock#L4344) |
| rust-openssl | 0.10.82 | [contrib/Cargo.lock:3433](https://github.com/ClickHouse/ClickHouse/blob/7d37b44fffdc5b7fafb18acd37bf6d60d7daca0c/contrib/Cargo.lock#L3433) |
| rustls | 0.23.49 | [contrib/Cargo.lock:4415](https://github.com/ClickHouse/ClickHouse/blob/7d37b44fffdc5b7fafb18acd37bf6d60d7daca0c/contrib/Cargo.lock#L4415) |
| rustls-webpki | 0.103.17 | [contrib/Cargo.lock:4439](https://github.com/ClickHouse/ClickHouse/blob/7d37b44fffdc5b7fafb18acd37bf6d60d7daca0c/contrib/Cargo.lock#L4439) |
| schannel | 0.1.30 | [contrib/Cargo.lock:4471](https://github.com/ClickHouse/ClickHouse/blob/7d37b44fffdc5b7fafb18acd37bf6d60d7daca0c/contrib/Cargo.lock#L4471) |
| security-framework | 3.7.0 | [contrib/Cargo.lock:4511](https://github.com/ClickHouse/ClickHouse/blob/7d37b44fffdc5b7fafb18acd37bf6d60d7daca0c/contrib/Cargo.lock#L4511) |
| security-framework-sys | 2.17.0 | [contrib/Cargo.lock:4524](https://github.com/ClickHouse/ClickHouse/blob/7d37b44fffdc5b7fafb18acd37bf6d60d7daca0c/contrib/Cargo.lock#L4524) |
| sha2 | 0.10.9 | [contrib/Cargo.lock:4638](https://github.com/ClickHouse/ClickHouse/blob/7d37b44fffdc5b7fafb18acd37bf6d60d7daca0c/contrib/Cargo.lock#L4638) |
| tiny-keccak | 2.0.2 | [contrib/Cargo.lock:5046](https://github.com/ClickHouse/ClickHouse/blob/7d37b44fffdc5b7fafb18acd37bf6d60d7daca0c/contrib/Cargo.lock#L5046) |

See [about these files](../../../README.md#about-these-files).
