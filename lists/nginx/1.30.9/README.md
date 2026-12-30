# nginx 1.30.9

The cryptography in the source of [nginx](https://github.com/nginx/nginx) 1.30.9, listed with [qnsqy-cbom](https://github.com/quantumsequrity/qnsqy-cbom) 1.2.0 on 30 December 2026.

**[nginx.cbom.json](nginx.cbom.json)** is the list as a CycloneDX 1.7 file. The tables below name everything in it.

Make it yourself:

```
git clone --depth 1 --branch release-1.30.9 https://github.com/nginx/nginx
npx qnsqy-cbom scan nginx --target-name nginx --target-version 1.30.9 --output nginx.cbom.json
```

## Algorithms

| Algorithm | Where |
|---|---|
| AES-128-CBC | [src/event/ngx_event_openssl.c:5005](https://github.com/nginx/nginx/blob/21dca23bb2faa1addffc4ba9b8fa0ff0e41f0a25/src/event/ngx_event_openssl.c#L5005)<br>[src/event/ngx_event_openssl.c:5059](https://github.com/nginx/nginx/blob/21dca23bb2faa1addffc4ba9b8fa0ff0e41f0a25/src/event/ngx_event_openssl.c#L5059) |
| AES-128-CCM | [src/event/quic/ngx_event_quic_protection.c:105](https://github.com/nginx/nginx/blob/21dca23bb2faa1addffc4ba9b8fa0ff0e41f0a25/src/event/quic/ngx_event_quic_protection.c#L105) |
| AES-128-CTR | [src/event/quic/ngx_event_quic_protection.c:72](https://github.com/nginx/nginx/blob/21dca23bb2faa1addffc4ba9b8fa0ff0e41f0a25/src/event/quic/ngx_event_quic_protection.c#L72)<br>[src/event/quic/ngx_event_quic_protection.c:106](https://github.com/nginx/nginx/blob/21dca23bb2faa1addffc4ba9b8fa0ff0e41f0a25/src/event/quic/ngx_event_quic_protection.c#L106) |
| AES-128-GCM | [src/event/quic/ngx_event_quic_protection.c:68](https://github.com/nginx/nginx/blob/21dca23bb2faa1addffc4ba9b8fa0ff0e41f0a25/src/event/quic/ngx_event_quic_protection.c#L68)<br>[src/event/quic/ngx_event_quic_protection.c:70](https://github.com/nginx/nginx/blob/21dca23bb2faa1addffc4ba9b8fa0ff0e41f0a25/src/event/quic/ngx_event_quic_protection.c#L70) |
| AES-256-CBC | [src/event/ngx_event_openssl.c:5009](https://github.com/nginx/nginx/blob/21dca23bb2faa1addffc4ba9b8fa0ff0e41f0a25/src/event/ngx_event_openssl.c#L5009)<br>[src/event/ngx_event_openssl.c:5063](https://github.com/nginx/nginx/blob/21dca23bb2faa1addffc4ba9b8fa0ff0e41f0a25/src/event/ngx_event_openssl.c#L5063) |
| AES-256-CTR | [src/event/quic/ngx_event_quic_protection.c:83](https://github.com/nginx/nginx/blob/21dca23bb2faa1addffc4ba9b8fa0ff0e41f0a25/src/event/quic/ngx_event_quic_protection.c#L83) |
| AES-256-GCM | [src/event/quic/ngx_event_quic_protection.c:79](https://github.com/nginx/nginx/blob/21dca23bb2faa1addffc4ba9b8fa0ff0e41f0a25/src/event/quic/ngx_event_quic_protection.c#L79)<br>[src/event/quic/ngx_event_quic_protection.c:81](https://github.com/nginx/nginx/blob/21dca23bb2faa1addffc4ba9b8fa0ff0e41f0a25/src/event/quic/ngx_event_quic_protection.c#L81)<br>[src/event/quic/ngx_event_quic_tokens.c:71](https://github.com/nginx/nginx/blob/21dca23bb2faa1addffc4ba9b8fa0ff0e41f0a25/src/event/quic/ngx_event_quic_tokens.c#L71)<br>and 1 more |
| ChaCha20 | [src/event/quic/ngx_event_quic_protection.c:97](https://github.com/nginx/nginx/blob/21dca23bb2faa1addffc4ba9b8fa0ff0e41f0a25/src/event/quic/ngx_event_quic_protection.c#L97)<br>[src/event/quic/ngx_event_quic_protection.c:629](https://github.com/nginx/nginx/blob/21dca23bb2faa1addffc4ba9b8fa0ff0e41f0a25/src/event/quic/ngx_event_quic_protection.c#L629) |
| ChaCha20-Poly1305 | [src/event/quic/ngx_event_quic_protection.c:90](https://github.com/nginx/nginx/blob/21dca23bb2faa1addffc4ba9b8fa0ff0e41f0a25/src/event/quic/ngx_event_quic_protection.c#L90)<br>[src/event/quic/ngx_event_quic_protection.c:92](https://github.com/nginx/nginx/blob/21dca23bb2faa1addffc4ba9b8fa0ff0e41f0a25/src/event/quic/ngx_event_quic_protection.c#L92)<br>[src/event/quic/ngx_event_quic_protection.c:95](https://github.com/nginx/nginx/blob/21dca23bb2faa1addffc4ba9b8fa0ff0e41f0a25/src/event/quic/ngx_event_quic_protection.c#L95)<br>and 1 more |
| HKDF | [src/event/quic/ngx_event_quic_protection.c:274](https://github.com/nginx/nginx/blob/21dca23bb2faa1addffc4ba9b8fa0ff0e41f0a25/src/event/quic/ngx_event_quic_protection.c#L274)<br>[src/event/quic/ngx_event_quic_protection.c:299](https://github.com/nginx/nginx/blob/21dca23bb2faa1addffc4ba9b8fa0ff0e41f0a25/src/event/quic/ngx_event_quic_protection.c#L299)<br>[src/event/quic/ngx_event_quic_protection.c:303](https://github.com/nginx/nginx/blob/21dca23bb2faa1addffc4ba9b8fa0ff0e41f0a25/src/event/quic/ngx_event_quic_protection.c#L303)<br>and 5 more |
| HMAC | [src/event/ngx_event_openssl.c:5025](https://github.com/nginx/nginx/blob/21dca23bb2faa1addffc4ba9b8fa0ff0e41f0a25/src/event/ngx_event_openssl.c#L5025)<br>[src/event/ngx_event_openssl.c:5030](https://github.com/nginx/nginx/blob/21dca23bb2faa1addffc4ba9b8fa0ff0e41f0a25/src/event/ngx_event_openssl.c#L5030)<br>[src/event/ngx_event_openssl.c:5068](https://github.com/nginx/nginx/blob/21dca23bb2faa1addffc4ba9b8fa0ff0e41f0a25/src/event/ngx_event_openssl.c#L5068)<br>and 1 more |
| SHA-1 | [src/event/ngx_event_openssl.c:4222](https://github.com/nginx/nginx/blob/21dca23bb2faa1addffc4ba9b8fa0ff0e41f0a25/src/event/ngx_event_openssl.c#L4222)<br>[src/event/ngx_event_openssl.c:4237](https://github.com/nginx/nginx/blob/21dca23bb2faa1addffc4ba9b8fa0ff0e41f0a25/src/event/ngx_event_openssl.c#L4237)<br>[src/event/ngx_event_openssl.c:4275](https://github.com/nginx/nginx/blob/21dca23bb2faa1addffc4ba9b8fa0ff0e41f0a25/src/event/ngx_event_openssl.c#L4275)<br>and 4 more |
| SHA-256 | [src/event/ngx_event_openssl.c:4986](https://github.com/nginx/nginx/blob/21dca23bb2faa1addffc4ba9b8fa0ff0e41f0a25/src/event/ngx_event_openssl.c#L4986)<br>[src/event/quic/ngx_event_quic_protection.c:73](https://github.com/nginx/nginx/blob/21dca23bb2faa1addffc4ba9b8fa0ff0e41f0a25/src/event/quic/ngx_event_quic_protection.c#L73)<br>[src/event/quic/ngx_event_quic_protection.c:99](https://github.com/nginx/nginx/blob/21dca23bb2faa1addffc4ba9b8fa0ff0e41f0a25/src/event/quic/ngx_event_quic_protection.c#L99)<br>and 3 more |
| SHA-384 | [src/event/quic/ngx_event_quic_protection.c:84](https://github.com/nginx/nginx/blob/21dca23bb2faa1addffc4ba9b8fa0ff0e41f0a25/src/event/quic/ngx_event_quic_protection.c#L84) |

## Chosen at run time

The list has the place of each of these calls. Most often the algorithm comes from a variable, a setting or a key. In the file they stand under "Unknown (chosen at run time)".

| Call | Where |
|---|---|
| `crypt_r` | [src/os/unix/ngx_user.c:25](https://github.com/nginx/nginx/blob/21dca23bb2faa1addffc4ba9b8fa0ff0e41f0a25/src/os/unix/ngx_user.c#L25) |
| `crypt` | [src/os/unix/ngx_user.c:53](https://github.com/nginx/nginx/blob/21dca23bb2faa1addffc4ba9b8fa0ff0e41f0a25/src/os/unix/ngx_user.c#L53) |

## TLS settings

| Protocol | Set in | Where |
|---|---|---|
| TLS | C program | [src/event/ngx_event_openssl.c:1799](https://github.com/nginx/nginx/blob/21dca23bb2faa1addffc4ba9b8fa0ff0e41f0a25/src/event/ngx_event_openssl.c#L1799) |
| TLS | C program | [src/event/ngx_event_openssl.c:928](https://github.com/nginx/nginx/blob/21dca23bb2faa1addffc4ba9b8fa0ff0e41f0a25/src/event/ngx_event_openssl.c#L928) |
| TLS 1.2 | C program | [src/event/ngx_event_openssl.c:377](https://github.com/nginx/nginx/blob/21dca23bb2faa1addffc4ba9b8fa0ff0e41f0a25/src/event/ngx_event_openssl.c#L377) |
| TLS 1.3 | C program | [src/event/ngx_event_openssl.c:411](https://github.com/nginx/nginx/blob/21dca23bb2faa1addffc4ba9b8fa0ff0e41f0a25/src/event/ngx_event_openssl.c#L411) |

See [about these files](../../../README.md#about-these-files).
