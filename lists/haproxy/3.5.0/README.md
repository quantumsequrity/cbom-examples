# HAProxy 3.5.0

The cryptography in the source of [HAProxy](https://github.com/haproxy/haproxy) 3.5.0, listed with [qnsqy-cbom](https://github.com/quantumsequrity/qnsqy-cbom) 1.2.0 on 30 December 2026.

**[haproxy.cbom.json](haproxy.cbom.json)** is the list as a CycloneDX 1.7 file. The tables below leave out tests, examples and the folders `scripts` and `.github`. The file has these places, too.

Make it yourself:

```
git clone --depth 1 --branch v3.5.0 https://github.com/haproxy/haproxy
npx qnsqy-cbom scan haproxy --target-name HAProxy --target-version 3.5.0 --output haproxy.cbom.json
```

## Algorithms

| Algorithm | Where |
|---|---|
| AES-128-CBC | [src/ssl_sample.c:347](https://github.com/haproxy/haproxy/blob/cf7df90c5e5f6e0629cfe1626be938c5739a8385/src/ssl_sample.c#L347)<br>[src/ssl_sock.c:1252](https://github.com/haproxy/haproxy/blob/cf7df90c5e5f6e0629cfe1626be938c5739a8385/src/ssl_sock.c#L1252)<br>[src/ssl_sock.c:1280](https://github.com/haproxy/haproxy/blob/cf7df90c5e5f6e0629cfe1626be938c5739a8385/src/ssl_sock.c#L1280) |
| AES-128-CCM | [include/haproxy/quic_tls.h:169](https://github.com/haproxy/haproxy/blob/cf7df90c5e5f6e0629cfe1626be938c5739a8385/include/haproxy/quic_tls.h#L169) |
| AES-128-CTR | [include/haproxy/quic_tls.h:275](https://github.com/haproxy/haproxy/blob/cf7df90c5e5f6e0629cfe1626be938c5739a8385/include/haproxy/quic_tls.h#L275)<br>[include/haproxy/quic_tls.h:1011](https://github.com/haproxy/haproxy/blob/cf7df90c5e5f6e0629cfe1626be938c5739a8385/include/haproxy/quic_tls.h#L1011) |
| AES-128-GCM | [include/haproxy/quic_tls.h:139](https://github.com/haproxy/haproxy/blob/cf7df90c5e5f6e0629cfe1626be938c5739a8385/include/haproxy/quic_tls.h#L139)<br>[include/haproxy/quic_tls.h:141](https://github.com/haproxy/haproxy/blob/cf7df90c5e5f6e0629cfe1626be938c5739a8385/include/haproxy/quic_tls.h#L141)<br>[include/haproxy/quic_tls.h:192](https://github.com/haproxy/haproxy/blob/cf7df90c5e5f6e0629cfe1626be938c5739a8385/include/haproxy/quic_tls.h#L192)<br>and 13 more |
| AES-128-KW | [src/jwe.c:389](https://github.com/haproxy/haproxy/blob/cf7df90c5e5f6e0629cfe1626be938c5739a8385/src/jwe.c#L389) |
| AES-192-CBC | [src/ssl_sample.c:351](https://github.com/haproxy/haproxy/blob/cf7df90c5e5f6e0629cfe1626be938c5739a8385/src/ssl_sample.c#L351) |
| AES-192-GCM | [src/ssl_sample.c:351](https://github.com/haproxy/haproxy/blob/cf7df90c5e5f6e0629cfe1626be938c5739a8385/src/ssl_sample.c#L351) |
| AES-192-KW | [src/jwe.c:390](https://github.com/haproxy/haproxy/blob/cf7df90c5e5f6e0629cfe1626be938c5739a8385/src/jwe.c#L390) |
| AES-256-CBC | [src/ssl_sample.c:355](https://github.com/haproxy/haproxy/blob/cf7df90c5e5f6e0629cfe1626be938c5739a8385/src/ssl_sample.c#L355)<br>[src/ssl_sock.c:1261](https://github.com/haproxy/haproxy/blob/cf7df90c5e5f6e0629cfe1626be938c5739a8385/src/ssl_sock.c#L1261)<br>[src/ssl_sock.c:1288](https://github.com/haproxy/haproxy/blob/cf7df90c5e5f6e0629cfe1626be938c5739a8385/src/ssl_sock.c#L1288) |
| AES-256-CTR | [include/haproxy/quic_tls.h:277](https://github.com/haproxy/haproxy/blob/cf7df90c5e5f6e0629cfe1626be938c5739a8385/include/haproxy/quic_tls.h#L277) |
| AES-256-GCM | [include/haproxy/quic_tls.h:146](https://github.com/haproxy/haproxy/blob/cf7df90c5e5f6e0629cfe1626be938c5739a8385/include/haproxy/quic_tls.h#L146)<br>[include/haproxy/quic_tls.h:148](https://github.com/haproxy/haproxy/blob/cf7df90c5e5f6e0629cfe1626be938c5739a8385/include/haproxy/quic_tls.h#L148)<br>[include/haproxy/quic_tls.h:193](https://github.com/haproxy/haproxy/blob/cf7df90c5e5f6e0629cfe1626be938c5739a8385/include/haproxy/quic_tls.h#L193)<br>and 2 more |
| AES-256-KW | [src/jwe.c:392](https://github.com/haproxy/haproxy/blob/cf7df90c5e5f6e0629cfe1626be938c5739a8385/src/jwe.c#L392) |
| ChaCha20 | [include/haproxy/quic_tls.h:271](https://github.com/haproxy/haproxy/blob/cf7df90c5e5f6e0629cfe1626be938c5739a8385/include/haproxy/quic_tls.h#L271)<br>[src/quic_tls.c:743](https://github.com/haproxy/haproxy/blob/cf7df90c5e5f6e0629cfe1626be938c5739a8385/src/quic_tls.c#L743) |
| ChaCha20-Poly1305 | [include/haproxy/quic_tls.h:162](https://github.com/haproxy/haproxy/blob/cf7df90c5e5f6e0629cfe1626be938c5739a8385/include/haproxy/quic_tls.h#L162)<br>[include/haproxy/quic_tls.h:164](https://github.com/haproxy/haproxy/blob/cf7df90c5e5f6e0629cfe1626be938c5739a8385/include/haproxy/quic_tls.h#L164)<br>[include/haproxy/quic_tls.h:190](https://github.com/haproxy/haproxy/blob/cf7df90c5e5f6e0629cfe1626be938c5739a8385/include/haproxy/quic_tls.h#L190)<br>and 1 more |
| EC | [src/jwe.c:1639](https://github.com/haproxy/haproxy/blob/cf7df90c5e5f6e0629cfe1626be938c5739a8385/src/jwe.c#L1639) |
| FFDH | [src/ssl_sock.c:2618](https://github.com/haproxy/haproxy/blob/cf7df90c5e5f6e0629cfe1626be938c5739a8385/src/ssl_sock.c#L2618)<br>[src/ssl_sock.c:2651](https://github.com/haproxy/haproxy/blob/cf7df90c5e5f6e0629cfe1626be938c5739a8385/src/ssl_sock.c#L2651) |
| HKDF | [src/quic_tls.c:340](https://github.com/haproxy/haproxy/blob/cf7df90c5e5f6e0629cfe1626be938c5739a8385/src/quic_tls.c#L340)<br>[src/quic_tls.c:343](https://github.com/haproxy/haproxy/blob/cf7df90c5e5f6e0629cfe1626be938c5739a8385/src/quic_tls.c#L343)<br>[src/quic_tls.c:346](https://github.com/haproxy/haproxy/blob/cf7df90c5e5f6e0629cfe1626be938c5739a8385/src/quic_tls.c#L346)<br>and 6 more |
| HMAC | [src/jwe.c:490](https://github.com/haproxy/haproxy/blob/cf7df90c5e5f6e0629cfe1626be938c5739a8385/src/jwe.c#L490)<br>[src/jws.c:488](https://github.com/haproxy/haproxy/blob/cf7df90c5e5f6e0629cfe1626be938c5739a8385/src/jws.c#L488)<br>[src/jwt.c:498](https://github.com/haproxy/haproxy/blob/cf7df90c5e5f6e0629cfe1626be938c5739a8385/src/jwt.c#L498)<br>and 2 more |
| RSA | [src/jwe.c:822](https://github.com/haproxy/haproxy/blob/cf7df90c5e5f6e0629cfe1626be938c5739a8385/src/jwe.c#L822)<br>[src/jwe.c:1429](https://github.com/haproxy/haproxy/blob/cf7df90c5e5f6e0629cfe1626be938c5739a8385/src/jwe.c#L1429)<br>[src/jwt.c:654](https://github.com/haproxy/haproxy/blob/cf7df90c5e5f6e0629cfe1626be938c5739a8385/src/jwt.c#L654)<br>and 1 more |
| RSA-OAEP | [src/jwe.c:826](https://github.com/haproxy/haproxy/blob/cf7df90c5e5f6e0629cfe1626be938c5739a8385/src/jwe.c#L826) |
| SHA-1 | [src/jwe.c:800](https://github.com/haproxy/haproxy/blob/cf7df90c5e5f6e0629cfe1626be938c5739a8385/src/jwe.c#L800)<br>[src/jwe.c:804](https://github.com/haproxy/haproxy/blob/cf7df90c5e5f6e0629cfe1626be938c5739a8385/src/jwe.c#L804)<br>[src/ssl_ckch.c:2252](https://github.com/haproxy/haproxy/blob/cf7df90c5e5f6e0629cfe1626be938c5739a8385/src/ssl_ckch.c#L2252)<br>and 2 more |
| SHA-224 | [src/ssl_sample.c:131](https://github.com/haproxy/haproxy/blob/cf7df90c5e5f6e0629cfe1626be938c5739a8385/src/ssl_sample.c#L131) |
| SHA-256 | [admin/cli/haproxy-dump-certs:71](https://github.com/haproxy/haproxy/blob/cf7df90c5e5f6e0629cfe1626be938c5739a8385/admin/cli/haproxy-dump-certs#L71)<br>[include/haproxy/quic_tls.h:256](https://github.com/haproxy/haproxy/blob/cf7df90c5e5f6e0629cfe1626be938c5739a8385/include/haproxy/quic_tls.h#L256)<br>[include/haproxy/quic_tls.h:1010](https://github.com/haproxy/haproxy/blob/cf7df90c5e5f6e0629cfe1626be938c5739a8385/include/haproxy/quic_tls.h#L1010)<br>and 30 more |
| SHA-384 | [include/haproxy/quic_tls.h:258](https://github.com/haproxy/haproxy/blob/cf7df90c5e5f6e0629cfe1626be938c5739a8385/include/haproxy/quic_tls.h#L258)<br>[src/jwe.c:481](https://github.com/haproxy/haproxy/blob/cf7df90c5e5f6e0629cfe1626be938c5739a8385/src/jwe.c#L481)<br>[src/jws.c:370](https://github.com/haproxy/haproxy/blob/cf7df90c5e5f6e0629cfe1626be938c5739a8385/src/jws.c#L370)<br>and 6 more |
| SHA-512 | [src/jwe.c:482](https://github.com/haproxy/haproxy/blob/cf7df90c5e5f6e0629cfe1626be938c5739a8385/src/jwe.c#L482)<br>[src/jws.c:375](https://github.com/haproxy/haproxy/blob/cf7df90c5e5f6e0629cfe1626be938c5739a8385/src/jws.c#L375)<br>[src/jws.c:478](https://github.com/haproxy/haproxy/blob/cf7df90c5e5f6e0629cfe1626be938c5739a8385/src/jws.c#L478)<br>and 5 more |

## Chosen at run time

The list has the place of each of these calls. Most often the algorithm comes from a variable, a setting or a key. In the file they stand under "Unknown (chosen at run time)".

| Call | Where |
|---|---|
| `crypt_r` | [src/auth.c:284](https://github.com/haproxy/haproxy/blob/cf7df90c5e5f6e0629cfe1626be938c5739a8385/src/auth.c#L284) |
| `crypt` | [src/auth.c:287](https://github.com/haproxy/haproxy/blob/cf7df90c5e5f6e0629cfe1626be938c5739a8385/src/auth.c#L287) |
| `crypt` | [src/cfgparse.c:1011](https://github.com/haproxy/haproxy/blob/cf7df90c5e5f6e0629cfe1626be938c5739a8385/src/cfgparse.c#L1011) |
| `EC_GROUP_new_by_curve_name` | [src/jwe.c:1563](https://github.com/haproxy/haproxy/blob/cf7df90c5e5f6e0629cfe1626be938c5739a8385/src/jwe.c#L1563) |
| `EVP_DigestSignInit` | [src/jws.c:392](https://github.com/haproxy/haproxy/blob/cf7df90c5e5f6e0629cfe1626be938c5739a8385/src/jws.c#L392) |
| `EVP_DigestVerifyInit` | [src/jwt.c:653](https://github.com/haproxy/haproxy/blob/cf7df90c5e5f6e0629cfe1626be938c5739a8385/src/jwt.c#L653) |
| `EVP_get_digestbynid` | [src/ssl_gencert.c:234](https://github.com/haproxy/haproxy/blob/cf7df90c5e5f6e0629cfe1626be938c5739a8385/src/ssl_gencert.c#L234) |
| `X509_sign` | [src/ssl_gencert.c:241](https://github.com/haproxy/haproxy/blob/cf7df90c5e5f6e0629cfe1626be938c5739a8385/src/ssl_gencert.c#L241) |
| `EVP_get_digestbyname` | [src/ssl_sample.c:605](https://github.com/haproxy/haproxy/blob/cf7df90c5e5f6e0629cfe1626be938c5739a8385/src/ssl_sample.c#L605) |
| `EVP_get_digestbyname` | [src/ssl_sample.c:620](https://github.com/haproxy/haproxy/blob/cf7df90c5e5f6e0629cfe1626be938c5739a8385/src/ssl_sample.c#L620) |
| `EVP_get_digestbyname` | [src/ssl_sample.c:690](https://github.com/haproxy/haproxy/blob/cf7df90c5e5f6e0629cfe1626be938c5739a8385/src/ssl_sample.c#L690) |

## Settings of TLS and other protocols

| Protocol | Set in | Where |
|---|---|---|
| SSL 3.0 | C program | [src/ssl_sock.c:2515](https://github.com/haproxy/haproxy/blob/cf7df90c5e5f6e0629cfe1626be938c5739a8385/src/ssl_sock.c#L2515) |
| SSL 3.0 | C program | [src/ssl_sock.c:2516](https://github.com/haproxy/haproxy/blob/cf7df90c5e5f6e0629cfe1626be938c5739a8385/src/ssl_sock.c#L2516) |
| SSL 3.0 | C program | [src/ssl_sock.c:2550](https://github.com/haproxy/haproxy/blob/cf7df90c5e5f6e0629cfe1626be938c5739a8385/src/ssl_sock.c#L2550) |
| TLS | C program | [src/ssl_clienthello.c:477](https://github.com/haproxy/haproxy/blob/cf7df90c5e5f6e0629cfe1626be938c5739a8385/src/ssl_clienthello.c#L477) |
| TLS | C program | [src/ssl_gencert.c:292](https://github.com/haproxy/haproxy/blob/cf7df90c5e5f6e0629cfe1626be938c5739a8385/src/ssl_gencert.c#L292) |
| TLS | C program | [src/ssl_sock.c:4388](https://github.com/haproxy/haproxy/blob/cf7df90c5e5f6e0629cfe1626be938c5739a8385/src/ssl_sock.c#L4388) |
| TLS | C program | [src/ssl_sock.c:5159](https://github.com/haproxy/haproxy/blob/cf7df90c5e5f6e0629cfe1626be938c5739a8385/src/ssl_sock.c#L5159) |
| TLS | C program | [src/ssl_sock.c:5680](https://github.com/haproxy/haproxy/blob/cf7df90c5e5f6e0629cfe1626be938c5739a8385/src/ssl_sock.c#L5680) |
| TLS | code | [src/haload_init.c:519](https://github.com/haproxy/haproxy/blob/cf7df90c5e5f6e0629cfe1626be938c5739a8385/src/haload_init.c#L519) |
| TLS 1.0 | C program | [src/ssl_sock.c:2520](https://github.com/haproxy/haproxy/blob/cf7df90c5e5f6e0629cfe1626be938c5739a8385/src/ssl_sock.c#L2520) |
| TLS 1.0 | C program | [src/ssl_sock.c:2521](https://github.com/haproxy/haproxy/blob/cf7df90c5e5f6e0629cfe1626be938c5739a8385/src/ssl_sock.c#L2521) |
| TLS 1.0 | C program | [src/ssl_sock.c:2554](https://github.com/haproxy/haproxy/blob/cf7df90c5e5f6e0629cfe1626be938c5739a8385/src/ssl_sock.c#L2554) |
| TLS 1.0 | C program | [src/ssl_sock.c:2558](https://github.com/haproxy/haproxy/blob/cf7df90c5e5f6e0629cfe1626be938c5739a8385/src/ssl_sock.c#L2558) |
| TLS 1.1 | C program | [src/ssl_sock.c:2525](https://github.com/haproxy/haproxy/blob/cf7df90c5e5f6e0629cfe1626be938c5739a8385/src/ssl_sock.c#L2525) |
| TLS 1.1 | C program | [src/ssl_sock.c:2526](https://github.com/haproxy/haproxy/blob/cf7df90c5e5f6e0629cfe1626be938c5739a8385/src/ssl_sock.c#L2526) |
| TLS 1.1 | C program | [src/ssl_sock.c:2562](https://github.com/haproxy/haproxy/blob/cf7df90c5e5f6e0629cfe1626be938c5739a8385/src/ssl_sock.c#L2562) |
| TLS 1.1 | C program | [src/ssl_sock.c:2566](https://github.com/haproxy/haproxy/blob/cf7df90c5e5f6e0629cfe1626be938c5739a8385/src/ssl_sock.c#L2566) |
| TLS 1.2 | C program | [src/ssl_sock.c:2531](https://github.com/haproxy/haproxy/blob/cf7df90c5e5f6e0629cfe1626be938c5739a8385/src/ssl_sock.c#L2531) |
| TLS 1.2 | C program | [src/ssl_sock.c:2532](https://github.com/haproxy/haproxy/blob/cf7df90c5e5f6e0629cfe1626be938c5739a8385/src/ssl_sock.c#L2532) |
| TLS 1.2 | C program | [src/ssl_sock.c:2570](https://github.com/haproxy/haproxy/blob/cf7df90c5e5f6e0629cfe1626be938c5739a8385/src/ssl_sock.c#L2570) |
| TLS 1.2 | C program | [src/ssl_sock.c:2574](https://github.com/haproxy/haproxy/blob/cf7df90c5e5f6e0629cfe1626be938c5739a8385/src/ssl_sock.c#L2574) |
| TLS 1.3 | C program | [src/quic_ssl.c:776](https://github.com/haproxy/haproxy/blob/cf7df90c5e5f6e0629cfe1626be938c5739a8385/src/quic_ssl.c#L776) |
| TLS 1.3 | C program | [src/quic_ssl.c:861](https://github.com/haproxy/haproxy/blob/cf7df90c5e5f6e0629cfe1626be938c5739a8385/src/quic_ssl.c#L861) |
| TLS 1.3 | C program | [src/ssl_sock.c:2579](https://github.com/haproxy/haproxy/blob/cf7df90c5e5f6e0629cfe1626be938c5739a8385/src/ssl_sock.c#L2579) |
| TLS 1.3 | C program | [src/ssl_sock.c:2585](https://github.com/haproxy/haproxy/blob/cf7df90c5e5f6e0629cfe1626be938c5739a8385/src/ssl_sock.c#L2585) |

See [about these files](../../../README.md#about-these-files).
