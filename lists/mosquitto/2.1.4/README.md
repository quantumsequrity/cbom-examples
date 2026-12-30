# Eclipse Mosquitto 2.1.4

The cryptography in the source of [Eclipse Mosquitto](https://github.com/eclipse-mosquitto/mosquitto) 2.1.4, listed with [qnsqy-cbom](https://github.com/quantumsequrity/qnsqy-cbom) 1.2.0 on 30 December 2026.

**[mosquitto.cbom.json](mosquitto.cbom.json)** is the list as a CycloneDX 1.7 file. The tables below leave out tests and documentation. The file has these places, too.

Make it yourself:

```
git clone --depth 1 --branch v2.1.4 https://github.com/eclipse-mosquitto/mosquitto
npx qnsqy-cbom scan mosquitto --target-name "Eclipse Mosquitto" --target-version 2.1.4 --output mosquitto.cbom.json
```

## Algorithms

| Algorithm | Where |
|---|---|
| PBKDF2-SHA-512 | [libcommon/password_common.c:194](https://github.com/eclipse-mosquitto/mosquitto/blob/d69b6b757d05857fc54fd3c12628f22cf4b1540d/libcommon/password_common.c#L194) |
| SHA-1 | [lib/net_ws.c:361](https://github.com/eclipse-mosquitto/mosquitto/blob/d69b6b757d05857fc54fd3c12628f22cf4b1540d/lib/net_ws.c#L361) |
| SHA-256 | [docker/1.6-openssl/Dockerfile:27](https://github.com/eclipse-mosquitto/mosquitto/blob/d69b6b757d05857fc54fd3c12628f22cf4b1540d/docker/1.6-openssl/Dockerfile#L27)<br>[docker/2.0-openssl/Dockerfile:28](https://github.com/eclipse-mosquitto/mosquitto/blob/d69b6b757d05857fc54fd3c12628f22cf4b1540d/docker/2.0-openssl/Dockerfile#L28)<br>[docker/2.1-alpine/Dockerfile:37](https://github.com/eclipse-mosquitto/mosquitto/blob/d69b6b757d05857fc54fd3c12628f22cf4b1540d/docker/2.1-alpine/Dockerfile#L37)<br>and 3 more |
| SHA-512 | [libcommon/password_common.c:189](https://github.com/eclipse-mosquitto/mosquitto/blob/d69b6b757d05857fc54fd3c12628f22cf4b1540d/libcommon/password_common.c#L189)<br>[libcommon/password_common.c:382](https://github.com/eclipse-mosquitto/mosquitto/blob/d69b6b757d05857fc54fd3c12628f22cf4b1540d/libcommon/password_common.c#L382) |

## TLS settings

| Protocol | Set in | Where |
|---|---|---|
| TLS | C program | [lib/net_mosq.c:728](https://github.com/eclipse-mosquitto/mosquitto/blob/d69b6b757d05857fc54fd3c12628f22cf4b1540d/lib/net_mosq.c#L728) |
| TLS | C program | [src/net.c:432](https://github.com/eclipse-mosquitto/mosquitto/blob/d69b6b757d05857fc54fd3c12628f22cf4b1540d/src/net.c#L432) |

## Libraries of cryptography

| Library | Version | Where |
|---|---|---|
| libargon2 | not named there | [vcpkg.json:5](https://github.com/eclipse-mosquitto/mosquitto/blob/d69b6b757d05857fc54fd3c12628f22cf4b1540d/vcpkg.json#L5) |
| OpenSSL | not named there | [vcpkg.json:14](https://github.com/eclipse-mosquitto/mosquitto/blob/d69b6b757d05857fc54fd3c12628f22cf4b1540d/vcpkg.json#L14) |

See [about these files](../../../README.md#about-these-files).
