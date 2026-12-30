# OpenVPN 2.7.10

The cryptography in the source of [OpenVPN](https://github.com/OpenVPN/openvpn) 2.7.10, listed with [qnsqy-cbom](https://github.com/quantumsequrity/qnsqy-cbom) 1.2.0 on 30 December 2026.

**[openvpn.cbom.json](openvpn.cbom.json)** is the list as a CycloneDX 1.7 file. The tables below leave out tests, examples and documentation. The file has these places too, and also `Unknown (TLS1-PRF)`, which the tables do not show.

Make it yourself:

```
git clone --depth 1 --branch v2.7.10 https://github.com/OpenVPN/openvpn
npx qnsqy-cbom scan openvpn --target-name OpenVPN --target-version 2.7.10 --output openvpn.cbom.json
```

## Algorithms

| Algorithm | Where |
|---|---|
| ChaCha20-Poly1305 | [src/openvpn/dco_win.c:1001](https://github.com/OpenVPN/openvpn/blob/fa51f369c51806271a75be813169e368dc13885d/src/openvpn/dco_win.c#L1001) |
| CTR_DRBG | [src/openvpn/crypto_mbedtls_legacy.c:355](https://github.com/OpenVPN/openvpn/blob/fa51f369c51806271a75be813169e368dc13885d/src/openvpn/crypto_mbedtls_legacy.c#L355)<br>[src/openvpn/crypto_mbedtls_legacy.c:356](https://github.com/OpenVPN/openvpn/blob/fa51f369c51806271a75be813169e368dc13885d/src/openvpn/crypto_mbedtls_legacy.c#L356)<br>[src/openvpn/crypto_mbedtls_legacy.c:387](https://github.com/OpenVPN/openvpn/blob/fa51f369c51806271a75be813169e368dc13885d/src/openvpn/crypto_mbedtls_legacy.c#L387) |
| EC-P-384 | [src/openvpn/ssl_openssl.c:826](https://github.com/OpenVPN/openvpn/blob/fa51f369c51806271a75be813169e368dc13885d/src/openvpn/ssl_openssl.c#L826) |
| HMAC | [src/openvpn/crypto_mbedtls_legacy.c:934](https://github.com/OpenVPN/openvpn/blob/fa51f369c51806271a75be813169e368dc13885d/src/openvpn/crypto_mbedtls_legacy.c#L934)<br>[src/openvpn/crypto_mbedtls_legacy.c:1037](https://github.com/OpenVPN/openvpn/blob/fa51f369c51806271a75be813169e368dc13885d/src/openvpn/crypto_mbedtls_legacy.c#L1037)<br>[src/openvpn/crypto_mbedtls_legacy.c:1041](https://github.com/OpenVPN/openvpn/blob/fa51f369c51806271a75be813169e368dc13885d/src/openvpn/crypto_mbedtls_legacy.c#L1041)<br>and 3 more |
| MD5 | [src/openvpn/crypto_openssl.c:1420](https://github.com/OpenVPN/openvpn/blob/fa51f369c51806271a75be813169e368dc13885d/src/openvpn/crypto_openssl.c#L1420)<br>[src/openvpn/crypto_openssl.c:1445](https://github.com/OpenVPN/openvpn/blob/fa51f369c51806271a75be813169e368dc13885d/src/openvpn/crypto_openssl.c#L1445)<br>[src/openvpn/cryptoapi.c:91](https://github.com/OpenVPN/openvpn/blob/fa51f369c51806271a75be813169e368dc13885d/src/openvpn/cryptoapi.c#L91) |
| RIPEMD-160 | [src/openvpn/ssl_mbedtls.c:60](https://github.com/OpenVPN/openvpn/blob/fa51f369c51806271a75be813169e368dc13885d/src/openvpn/ssl_mbedtls.c#L60) |
| RSA-PKCS1-1.5 | [src/openvpn/pkcs11_openssl.c:170](https://github.com/OpenVPN/openvpn/blob/fa51f369c51806271a75be813169e368dc13885d/src/openvpn/pkcs11_openssl.c#L170) |
| SHA-1 | [src/openvpn/crypto_openssl.c:1420](https://github.com/OpenVPN/openvpn/blob/fa51f369c51806271a75be813169e368dc13885d/src/openvpn/crypto_openssl.c#L1420)<br>[src/openvpn/crypto_openssl.c:1445](https://github.com/OpenVPN/openvpn/blob/fa51f369c51806271a75be813169e368dc13885d/src/openvpn/crypto_openssl.c#L1445)<br>[src/openvpn/cryptoapi.c:95](https://github.com/OpenVPN/openvpn/blob/fa51f369c51806271a75be813169e368dc13885d/src/openvpn/cryptoapi.c#L95)<br>and 4 more |
| SHA-224 | [src/openvpn/ssl_mbedtls.c:61](https://github.com/OpenVPN/openvpn/blob/fa51f369c51806271a75be813169e368dc13885d/src/openvpn/ssl_mbedtls.c#L61)<br>[src/openvpn/ssl_mbedtls.c:70](https://github.com/OpenVPN/openvpn/blob/fa51f369c51806271a75be813169e368dc13885d/src/openvpn/ssl_mbedtls.c#L70) |
| SHA-256 | [dev-tools/gen-release-tarballs.sh:225](https://github.com/OpenVPN/openvpn/blob/fa51f369c51806271a75be813169e368dc13885d/dev-tools/gen-release-tarballs.sh#L225)<br>[src/openvpn/cryptoapi.c:99](https://github.com/OpenVPN/openvpn/blob/fa51f369c51806271a75be813169e368dc13885d/src/openvpn/cryptoapi.c#L99)<br>[src/openvpn/ssl_mbedtls.c:61](https://github.com/OpenVPN/openvpn/blob/fa51f369c51806271a75be813169e368dc13885d/src/openvpn/ssl_mbedtls.c#L61)<br>and 4 more |
| SHA-384 | [src/openvpn/cryptoapi.c:103](https://github.com/OpenVPN/openvpn/blob/fa51f369c51806271a75be813169e368dc13885d/src/openvpn/cryptoapi.c#L103)<br>[src/openvpn/ssl_mbedtls.c:62](https://github.com/OpenVPN/openvpn/blob/fa51f369c51806271a75be813169e368dc13885d/src/openvpn/ssl_mbedtls.c#L62)<br>[src/openvpn/ssl_mbedtls.c:71](https://github.com/OpenVPN/openvpn/blob/fa51f369c51806271a75be813169e368dc13885d/src/openvpn/ssl_mbedtls.c#L71) |
| SHA-512 | [src/openvpn/cryptoapi.c:107](https://github.com/OpenVPN/openvpn/blob/fa51f369c51806271a75be813169e368dc13885d/src/openvpn/cryptoapi.c#L107)<br>[src/openvpn/ssl_mbedtls.c:62](https://github.com/OpenVPN/openvpn/blob/fa51f369c51806271a75be813169e368dc13885d/src/openvpn/ssl_mbedtls.c#L62)<br>[src/openvpn/ssl_mbedtls.c:71](https://github.com/OpenVPN/openvpn/blob/fa51f369c51806271a75be813169e368dc13885d/src/openvpn/ssl_mbedtls.c#L71) |

## Chosen at run time

The list has the place of each of these calls. Most often the algorithm comes from a variable, a setting or a key. In the file they stand under "Unknown (chosen at run time)".

| Call | Where |
|---|---|
| `mbedtls_cipher_info_from_string` | [src/openvpn/crypto_mbedtls_legacy.c:412](https://github.com/OpenVPN/openvpn/blob/fa51f369c51806271a75be813169e368dc13885d/src/openvpn/crypto_mbedtls_legacy.c#L412) |
| `mbedtls_md_info_from_string` | [src/openvpn/crypto_mbedtls_legacy.c:788](https://github.com/OpenVPN/openvpn/blob/fa51f369c51806271a75be813169e368dc13885d/src/openvpn/crypto_mbedtls_legacy.c#L788) |
| `mbedtls_md_info_from_string` | [src/openvpn/crypto_mbedtls_legacy.c:806](https://github.com/OpenVPN/openvpn/blob/fa51f369c51806271a75be813169e368dc13885d/src/openvpn/crypto_mbedtls_legacy.c#L806) |
| `EVP_get_cipherbyname` | [src/openvpn/crypto_openssl.c:389](https://github.com/OpenVPN/openvpn/blob/fa51f369c51806271a75be813169e368dc13885d/src/openvpn/crypto_openssl.c#L389) |
| `EVP_get_cipherbynid` | [src/openvpn/crypto_openssl.c:392](https://github.com/OpenVPN/openvpn/blob/fa51f369c51806271a75be813169e368dc13885d/src/openvpn/crypto_openssl.c#L392) |
| `EVP_get_digestbyname` | [src/openvpn/crypto_openssl.c:456](https://github.com/OpenVPN/openvpn/blob/fa51f369c51806271a75be813169e368dc13885d/src/openvpn/crypto_openssl.c#L456) |
| `EVP_get_digestbynid` | [src/openvpn/crypto_openssl.c:459](https://github.com/OpenVPN/openvpn/blob/fa51f369c51806271a75be813169e368dc13885d/src/openvpn/crypto_openssl.c#L459) |
| `EVP_CIPHER_fetch` | [src/openvpn/crypto_openssl.c:615](https://github.com/OpenVPN/openvpn/blob/fa51f369c51806271a75be813169e368dc13885d/src/openvpn/crypto_openssl.c#L615) |
| `EVP_CIPHER_fetch` | [src/openvpn/crypto_openssl.c:736](https://github.com/OpenVPN/openvpn/blob/fa51f369c51806271a75be813169e368dc13885d/src/openvpn/crypto_openssl.c#L736) |
| `EVP_MD_fetch` | [src/openvpn/crypto_openssl.c:1024](https://github.com/OpenVPN/openvpn/blob/fa51f369c51806271a75be813169e368dc13885d/src/openvpn/crypto_openssl.c#L1024) |
| `EVP_MD_fetch` | [src/openvpn/crypto_openssl.c:1044](https://github.com/OpenVPN/openvpn/blob/fa51f369c51806271a75be813169e368dc13885d/src/openvpn/crypto_openssl.c#L1044) |
| `EVP_get_cipherbyname` | [src/openvpn/openssl_compat.h:131](https://github.com/OpenVPN/openvpn/blob/fa51f369c51806271a75be813169e368dc13885d/src/openvpn/openssl_compat.h#L131) |
| `EVP_get_digestbyname` | [src/openvpn/openssl_compat.h:139](https://github.com/OpenVPN/openvpn/blob/fa51f369c51806271a75be813169e368dc13885d/src/openvpn/openssl_compat.h#L139) |
| `EVP_get_digestbyname` | [src/openvpn/pkcs11_openssl.c:91](https://github.com/OpenVPN/openvpn/blob/fa51f369c51806271a75be813169e368dc13885d/src/openvpn/pkcs11_openssl.c#L91) |
| `mbedtls_md_info_from_type` | [src/openvpn/ssl_mbedtls.c:683](https://github.com/OpenVPN/openvpn/blob/fa51f369c51806271a75be813169e368dc13885d/src/openvpn/ssl_mbedtls.c#L683) |
| `EVP_MD_fetch` | [src/openvpn/xkey_helper.c:66](https://github.com/OpenVPN/openvpn/blob/fa51f369c51806271a75be813169e368dc13885d/src/openvpn/xkey_helper.c#L66) |
| `EVP_PKEY_CTX_new_from_name` | [src/openvpn/xkey_helper.c:134](https://github.com/OpenVPN/openvpn/blob/fa51f369c51806271a75be813169e368dc13885d/src/openvpn/xkey_helper.c#L134) |
| `EVP_get_digestbyname` | [src/openvpn/xkey_helper.c:347](https://github.com/OpenVPN/openvpn/blob/fa51f369c51806271a75be813169e368dc13885d/src/openvpn/xkey_helper.c#L347) |
| `EVP_get_digestbyname` | [src/openvpn/xkey_helper.c:355](https://github.com/OpenVPN/openvpn/blob/fa51f369c51806271a75be813169e368dc13885d/src/openvpn/xkey_helper.c#L355) |
| `EVP_PKEY_CTX_new_from_name` | [src/openvpn/xkey_provider.c:274](https://github.com/OpenVPN/openvpn/blob/fa51f369c51806271a75be813169e368dc13885d/src/openvpn/xkey_provider.c#L274) |
| `EVP_get_digestbyname` | [src/openvpn/xkey_provider.c:729](https://github.com/OpenVPN/openvpn/blob/fa51f369c51806271a75be813169e368dc13885d/src/openvpn/xkey_provider.c#L729) |
| `EVP_MD_fetch` | [src/openvpn/xkey_provider.c:1056](https://github.com/OpenVPN/openvpn/blob/fa51f369c51806271a75be813169e368dc13885d/src/openvpn/xkey_provider.c#L1056) |

## TLS settings

| Protocol | Set in | Where |
|---|---|---|
| TLS | C program | [src/openvpn/ssl_mbedtls.c:1173](https://github.com/OpenVPN/openvpn/blob/fa51f369c51806271a75be813169e368dc13885d/src/openvpn/ssl_mbedtls.c#L1173)<br>[src/openvpn/ssl_openssl.c:2623](https://github.com/OpenVPN/openvpn/blob/fa51f369c51806271a75be813169e368dc13885d/src/openvpn/ssl_openssl.c#L2623)<br>[src/openvpn/ssl_openssl.c:294](https://github.com/OpenVPN/openvpn/blob/fa51f369c51806271a75be813169e368dc13885d/src/openvpn/ssl_openssl.c#L294)<br>and 4 more |

## Libraries of cryptography

| Library | Version | Where |
|---|---|---|
| OpenSSL | not named there | [contrib/vcpkg-manifests/mingw/vcpkg.json:6](https://github.com/OpenVPN/openvpn/blob/fa51f369c51806271a75be813169e368dc13885d/contrib/vcpkg-manifests/mingw/vcpkg.json#L6)<br>[contrib/vcpkg-manifests/windows/vcpkg.json:7](https://github.com/OpenVPN/openvpn/blob/fa51f369c51806271a75be813169e368dc13885d/contrib/vcpkg-manifests/windows/vcpkg.json#L7)<br>[contrib/vcpkg-ports/pkcs11-helper/vcpkg.json:9](https://github.com/OpenVPN/openvpn/blob/fa51f369c51806271a75be813169e368dc13885d/contrib/vcpkg-ports/pkcs11-helper/vcpkg.json#L9) |

See [about these files](../../../README.md#about-these-files).
