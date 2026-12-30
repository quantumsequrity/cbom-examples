# Open WebUI 0.14.3

The cryptography in the source of [Open WebUI](https://github.com/open-webui/open-webui) 0.14.3, listed with [qnsqy-cbom](https://github.com/quantumsequrity/qnsqy-cbom) 1.2.0 on 30 December 2026.

**[open-webui.cbom.json](open-webui.cbom.json)** is the list as a CycloneDX 1.7 file. The tables below leave out the folder `scripts`. The file has these places, too.

Make it yourself:

```
git clone --depth 1 --branch v0.14.3 https://github.com/open-webui/open-webui
npx qnsqy-cbom scan open-webui --target-name "Open WebUI" --target-version 0.14.3 --output open-webui.cbom.json
```

## Algorithms

| Algorithm | Where |
|---|---|
| AES-128-CBC | [backend/open_webui/models/oauth_sessions.py:76](https://github.com/open-webui/open-webui/blob/dd63cdd5ee1124ca10ac73bdea8fae7744dc5be5/backend/open_webui/models/oauth_sessions.py#L76)<br>[backend/open_webui/utils/apps.py:157](https://github.com/open-webui/open-webui/blob/dd63cdd5ee1124ca10ac73bdea8fae7744dc5be5/backend/open_webui/utils/apps.py#L157)<br>[backend/open_webui/utils/calendar.py:624](https://github.com/open-webui/open-webui/blob/dd63cdd5ee1124ca10ac73bdea8fae7744dc5be5/backend/open_webui/utils/calendar.py#L624)<br>and 5 more |
| AES-256-GCM | [backend/open_webui/utils/auth.py:145](https://github.com/open-webui/open-webui/blob/dd63cdd5ee1124ca10ac73bdea8fae7744dc5be5/backend/open_webui/utils/auth.py#L145) |
| Argon2 | [backend/open_webui/utils/auth.py:179](https://github.com/open-webui/open-webui/blob/dd63cdd5ee1124ca10ac73bdea8fae7744dc5be5/backend/open_webui/utils/auth.py#L179)<br>[backend/open_webui/utils/auth.py:210](https://github.com/open-webui/open-webui/blob/dd63cdd5ee1124ca10ac73bdea8fae7744dc5be5/backend/open_webui/utils/auth.py#L210) |
| bcrypt | [backend/open_webui/utils/auth.py:181](https://github.com/open-webui/open-webui/blob/dd63cdd5ee1124ca10ac73bdea8fae7744dc5be5/backend/open_webui/utils/auth.py#L181)<br>[backend/open_webui/utils/auth.py:217](https://github.com/open-webui/open-webui/blob/dd63cdd5ee1124ca10ac73bdea8fae7744dc5be5/backend/open_webui/utils/auth.py#L217) |
| ChaCha20 | [src/lib/encryption/vendor/encryption_bg.wasm](https://github.com/open-webui/open-webui/blob/dd63cdd5ee1124ca10ac73bdea8fae7744dc5be5/src/lib/encryption/vendor/encryption_bg.wasm)<br>[static/sql.js/sql-wasm.wasm](https://github.com/open-webui/open-webui/blob/dd63cdd5ee1124ca10ac73bdea8fae7744dc5be5/static/sql.js/sql-wasm.wasm) |
| EC-P-256 | [backend/open_webui/utils/session_binding.py:58](https://github.com/open-webui/open-webui/blob/dd63cdd5ee1124ca10ac73bdea8fae7744dc5be5/backend/open_webui/utils/session_binding.py#L58)<br>[src/lib/encryption/vendor/encryption_bg.wasm](https://github.com/open-webui/open-webui/blob/dd63cdd5ee1124ca10ac73bdea8fae7744dc5be5/src/lib/encryption/vendor/encryption_bg.wasm) |
| EC-P-384 | [src/lib/encryption/vendor/encryption_bg.wasm](https://github.com/open-webui/open-webui/blob/dd63cdd5ee1124ca10ac73bdea8fae7744dc5be5/src/lib/encryption/vendor/encryption_bg.wasm) |
| EC-secp256k1 | [src/lib/encryption/vendor/encryption_bg.wasm](https://github.com/open-webui/open-webui/blob/dd63cdd5ee1124ca10ac73bdea8fae7744dc5be5/src/lib/encryption/vendor/encryption_bg.wasm) |
| ECDSA-P-256 | [src/lib/stores/sessionBinding.ts:22](https://github.com/open-webui/open-webui/blob/dd63cdd5ee1124ca10ac73bdea8fae7744dc5be5/src/lib/stores/sessionBinding.ts#L22) |
| ECDSA-P-256-SHA-256 | [backend/open_webui/utils/oauth.py:2634](https://github.com/open-webui/open-webui/blob/dd63cdd5ee1124ca10ac73bdea8fae7744dc5be5/backend/open_webui/utils/oauth.py#L2634) |
| ECDSA-P-384-SHA-384 | [backend/open_webui/utils/oauth.py:2634](https://github.com/open-webui/open-webui/blob/dd63cdd5ee1124ca10ac73bdea8fae7744dc5be5/backend/open_webui/utils/oauth.py#L2634) |
| ECDSA-P-521-SHA-512 | [backend/open_webui/utils/oauth.py:2634](https://github.com/open-webui/open-webui/blob/dd63cdd5ee1124ca10ac73bdea8fae7744dc5be5/backend/open_webui/utils/oauth.py#L2634) |
| ECDSA-SHA-256 | [backend/open_webui/utils/session_binding.py:61](https://github.com/open-webui/open-webui/blob/dd63cdd5ee1124ca10ac73bdea8fae7744dc5be5/backend/open_webui/utils/session_binding.py#L61)<br>[src/lib/stores/sessionBinding.ts:47](https://github.com/open-webui/open-webui/blob/dd63cdd5ee1124ca10ac73bdea8fae7744dc5be5/src/lib/stores/sessionBinding.ts#L47) |
| EdDSA | [backend/open_webui/socket/apps.py:180](https://github.com/open-webui/open-webui/blob/dd63cdd5ee1124ca10ac73bdea8fae7744dc5be5/backend/open_webui/socket/apps.py#L180) |
| HKDF-SHA-256 | [backend/open_webui/utils/apps.py:154](https://github.com/open-webui/open-webui/blob/dd63cdd5ee1124ca10ac73bdea8fae7744dc5be5/backend/open_webui/utils/apps.py#L154)<br>[backend/open_webui/utils/calendar.py:621](https://github.com/open-webui/open-webui/blob/dd63cdd5ee1124ca10ac73bdea8fae7744dc5be5/backend/open_webui/utils/calendar.py#L621)<br>[backend/open_webui/utils/machines/ssh.py:41](https://github.com/open-webui/open-webui/blob/dd63cdd5ee1124ca10ac73bdea8fae7744dc5be5/backend/open_webui/utils/machines/ssh.py#L41)<br>and 1 more |
| HMAC-SHA-256 | [backend/open_webui/models/oauth_sessions.py:76](https://github.com/open-webui/open-webui/blob/dd63cdd5ee1124ca10ac73bdea8fae7744dc5be5/backend/open_webui/models/oauth_sessions.py#L76)<br>[backend/open_webui/utils/apps.py:157](https://github.com/open-webui/open-webui/blob/dd63cdd5ee1124ca10ac73bdea8fae7744dc5be5/backend/open_webui/utils/apps.py#L157)<br>[backend/open_webui/utils/apps.py:162](https://github.com/open-webui/open-webui/blob/dd63cdd5ee1124ca10ac73bdea8fae7744dc5be5/backend/open_webui/utils/apps.py#L162)<br>and 12 more |
| ML-KEM | [src/lib/encryption/vendor/encryption_bg.wasm](https://github.com/open-webui/open-webui/blob/dd63cdd5ee1124ca10ac73bdea8fae7744dc5be5/src/lib/encryption/vendor/encryption_bg.wasm) |
| RSA-PKCS1-1.5-SHA-256 | [backend/open_webui/utils/oauth.py:2634](https://github.com/open-webui/open-webui/blob/dd63cdd5ee1124ca10ac73bdea8fae7744dc5be5/backend/open_webui/utils/oauth.py#L2634) |
| RSA-PKCS1-1.5-SHA-384 | [backend/open_webui/utils/oauth.py:2634](https://github.com/open-webui/open-webui/blob/dd63cdd5ee1124ca10ac73bdea8fae7744dc5be5/backend/open_webui/utils/oauth.py#L2634) |
| RSA-PKCS1-1.5-SHA-512 | [backend/open_webui/utils/oauth.py:2634](https://github.com/open-webui/open-webui/blob/dd63cdd5ee1124ca10ac73bdea8fae7744dc5be5/backend/open_webui/utils/oauth.py#L2634) |
| SHA-1 | [backend/open_webui/utils/canvases.py:1065](https://github.com/open-webui/open-webui/blob/dd63cdd5ee1124ca10ac73bdea8fae7744dc5be5/backend/open_webui/utils/canvases.py#L1065) |
| SHA-256 | [backend/open_webui/migrations/versions/3b7e1c9a5f20_hash_api_keys.py:44](https://github.com/open-webui/open-webui/blob/dd63cdd5ee1124ca10ac73bdea8fae7744dc5be5/backend/open_webui/migrations/versions/3b7e1c9a5f20_hash_api_keys.py#L44)<br>[backend/open_webui/models/oauth_sessions.py:70](https://github.com/open-webui/open-webui/blob/dd63cdd5ee1124ca10ac73bdea8fae7744dc5be5/backend/open_webui/models/oauth_sessions.py#L70)<br>[backend/open_webui/models/users.py:464](https://github.com/open-webui/open-webui/blob/dd63cdd5ee1124ca10ac73bdea8fae7744dc5be5/backend/open_webui/models/users.py#L464)<br>and 39 more |
| SHA-512 | [src/lib/encryption/vendor/encryption_bg.wasm](https://github.com/open-webui/open-webui/blob/dd63cdd5ee1124ca10ac73bdea8fae7744dc5be5/src/lib/encryption/vendor/encryption_bg.wasm) |
| SHA3 | [src/lib/encryption/vendor/encryption_bg.wasm](https://github.com/open-webui/open-webui/blob/dd63cdd5ee1124ca10ac73bdea8fae7744dc5be5/src/lib/encryption/vendor/encryption_bg.wasm) |

## Chosen at run time

The list has the place of each of these calls. Most often the algorithm comes from a variable, a setting or a key. In the file they stand under "Unknown (chosen at run time)".

| Call | Where |
|---|---|
| `jwt.encode` | [backend/open_webui/utils/sessions.py:65](https://github.com/open-webui/open-webui/blob/dd63cdd5ee1124ca10ac73bdea8fae7744dc5be5/backend/open_webui/utils/sessions.py#L65) |

## TLS settings

| Protocol | Set in | Where |
|---|---|---|
| TLS | code | [backend/open_webui/env.py:575](https://github.com/open-webui/open-webui/blob/dd63cdd5ee1124ca10ac73bdea8fae7744dc5be5/backend/open_webui/env.py#L575)<br>[backend/open_webui/retrieval/web/searxng.py:31](https://github.com/open-webui/open-webui/blob/dd63cdd5ee1124ca10ac73bdea8fae7744dc5be5/backend/open_webui/retrieval/web/searxng.py#L31)<br>[backend/open_webui/retrieval/web/utils.py:364](https://github.com/open-webui/open-webui/blob/dd63cdd5ee1124ca10ac73bdea8fae7744dc5be5/backend/open_webui/retrieval/web/utils.py#L364) |

## Libraries of cryptography

| Library | Version | Where |
|---|---|---|
| aes | 0.8.4 | [crypto/encryption/Cargo.lock:17](https://github.com/open-webui/open-webui/blob/dd63cdd5ee1124ca10ac73bdea8fae7744dc5be5/crypto/encryption/Cargo.lock#L17) |
| aes-gcm | 0.10.3 | [crypto/encryption/Cargo.lock:28](https://github.com/open-webui/open-webui/blob/dd63cdd5ee1124ca10ac73bdea8fae7744dc5be5/crypto/encryption/Cargo.lock#L28) |
| argon2-cffi | 25.1.0 | [backend/requirements-slim.txt:19](https://github.com/open-webui/open-webui/blob/dd63cdd5ee1124ca10ac73bdea8fae7744dc5be5/backend/requirements-slim.txt#L19)<br>[backend/requirements.txt:14](https://github.com/open-webui/open-webui/blob/dd63cdd5ee1124ca10ac73bdea8fae7744dc5be5/backend/requirements.txt#L14)<br>[pyproject.toml:22](https://github.com/open-webui/open-webui/blob/dd63cdd5ee1124ca10ac73bdea8fae7744dc5be5/pyproject.toml#L22)<br>and 1 more |
| argon2-cffi-bindings | 25.1.0 | [uv.lock:221](https://github.com/open-webui/open-webui/blob/dd63cdd5ee1124ca10ac73bdea8fae7744dc5be5/uv.lock#L221) |
| AsyncSSH | 2.24.1 | [backend/requirements-slim.txt:31](https://github.com/open-webui/open-webui/blob/dd63cdd5ee1124ca10ac73bdea8fae7744dc5be5/backend/requirements-slim.txt#L31)<br>[backend/requirements.txt:26](https://github.com/open-webui/open-webui/blob/dd63cdd5ee1124ca10ac73bdea8fae7744dc5be5/backend/requirements.txt#L26)<br>[pyproject.toml:31](https://github.com/open-webui/open-webui/blob/dd63cdd5ee1124ca10ac73bdea8fae7744dc5be5/pyproject.toml#L31)<br>and 1 more |
| Authlib | 1.9.11 | [backend/requirements-slim.txt:21](https://github.com/open-webui/open-webui/blob/dd63cdd5ee1124ca10ac73bdea8fae7744dc5be5/backend/requirements-slim.txt#L21)<br>[backend/requirements.txt:16](https://github.com/open-webui/open-webui/blob/dd63cdd5ee1124ca10ac73bdea8fae7744dc5be5/backend/requirements.txt#L16)<br>[pyproject.toml:24](https://github.com/open-webui/open-webui/blob/dd63cdd5ee1124ca10ac73bdea8fae7744dc5be5/pyproject.toml#L24)<br>and 1 more |
| bcrypt | 5.0.0 | [backend/requirements-slim.txt:18](https://github.com/open-webui/open-webui/blob/dd63cdd5ee1124ca10ac73bdea8fae7744dc5be5/backend/requirements-slim.txt#L18)<br>[backend/requirements.txt:13](https://github.com/open-webui/open-webui/blob/dd63cdd5ee1124ca10ac73bdea8fae7744dc5be5/backend/requirements.txt#L13)<br>[pyproject.toml:21](https://github.com/open-webui/open-webui/blob/dd63cdd5ee1124ca10ac73bdea8fae7744dc5be5/pyproject.toml#L21)<br>and 1 more |
| chacha20 | 0.10.2 | [crypto/encryption/Cargo.lock:161](https://github.com/open-webui/open-webui/blob/dd63cdd5ee1124ca10ac73bdea8fae7744dc5be5/crypto/encryption/Cargo.lock#L161) |
| chacha20 | 0.9.1 | [crypto/encryption/Cargo.lock:150](https://github.com/open-webui/open-webui/blob/dd63cdd5ee1124ca10ac73bdea8fae7744dc5be5/crypto/encryption/Cargo.lock#L150) |
| chacha20poly1305 | 0.10.1 | [crypto/encryption/Cargo.lock:172](https://github.com/open-webui/open-webui/blob/dd63cdd5ee1124ca10ac73bdea8fae7744dc5be5/crypto/encryption/Cargo.lock#L172) |
| ctr | 0.9.2 | [crypto/encryption/Cargo.lock:324](https://github.com/open-webui/open-webui/blob/dd63cdd5ee1124ca10ac73bdea8fae7744dc5be5/crypto/encryption/Cargo.lock#L324) |
| curve25519-dalek | 4.1.3 | [crypto/encryption/Cargo.lock:342](https://github.com/open-webui/open-webui/blob/dd63cdd5ee1124ca10ac73bdea8fae7744dc5be5/crypto/encryption/Cargo.lock#L342) |
| curve25519-dalek | 5.0.0 | [crypto/encryption/Cargo.lock:358](https://github.com/open-webui/open-webui/blob/dd63cdd5ee1124ca10ac73bdea8fae7744dc5be5/crypto/encryption/Cargo.lock#L358) |
| ecdsa | 0.16.9 | [crypto/encryption/Cargo.lock:428](https://github.com/open-webui/open-webui/blob/dd63cdd5ee1124ca10ac73bdea8fae7744dc5be5/crypto/encryption/Cargo.lock#L428) |
| ed25519 | 2.2.3 | [crypto/encryption/Cargo.lock:442](https://github.com/open-webui/open-webui/blob/dd63cdd5ee1124ca10ac73bdea8fae7744dc5be5/crypto/encryption/Cargo.lock#L442) |
| ed25519-dalek | 2.2.0 | [crypto/encryption/Cargo.lock:452](https://github.com/open-webui/open-webui/blob/dd63cdd5ee1124ca10ac73bdea8fae7744dc5be5/crypto/encryption/Cargo.lock#L452) |
| elliptic-curve | 0.13.8 | [crypto/encryption/Cargo.lock:473](https://github.com/open-webui/open-webui/blob/dd63cdd5ee1124ca10ac73bdea8fae7744dc5be5/crypto/encryption/Cargo.lock#L473) |
| ghash | 0.5.1 | [crypto/encryption/Cargo.lock:584](https://github.com/open-webui/open-webui/blob/dd63cdd5ee1124ca10ac73bdea8fae7744dc5be5/crypto/encryption/Cargo.lock#L584) |
| hkdf | 0.12.4 | [crypto/encryption/Cargo.lock:648](https://github.com/open-webui/open-webui/blob/dd63cdd5ee1124ca10ac73bdea8fae7744dc5be5/crypto/encryption/Cargo.lock#L648) |
| hkdf | 0.13.0 | [crypto/encryption/Cargo.lock:657](https://github.com/open-webui/open-webui/blob/dd63cdd5ee1124ca10ac73bdea8fae7744dc5be5/crypto/encryption/Cargo.lock#L657) |
| hmac | 0.12.1 | [crypto/encryption/Cargo.lock:666](https://github.com/open-webui/open-webui/blob/dd63cdd5ee1124ca10ac73bdea8fae7744dc5be5/crypto/encryption/Cargo.lock#L666) |
| hmac | 0.13.0 | [crypto/encryption/Cargo.lock:675](https://github.com/open-webui/open-webui/blob/dd63cdd5ee1124ca10ac73bdea8fae7744dc5be5/crypto/encryption/Cargo.lock#L675) |
| http-signature | 1.4.0 | [package-lock.json:9759](https://github.com/open-webui/open-webui/blob/dd63cdd5ee1124ca10ac73bdea8fae7744dc5be5/package-lock.json#L9759) |
| ItsDangerous | 2.2.0 | [backend/requirements-slim.txt:11](https://github.com/open-webui/open-webui/blob/dd63cdd5ee1124ca10ac73bdea8fae7744dc5be5/backend/requirements-slim.txt#L11)<br>[backend/requirements.txt:6](https://github.com/open-webui/open-webui/blob/dd63cdd5ee1124ca10ac73bdea8fae7744dc5be5/backend/requirements.txt#L6)<br>[pyproject.toml:14](https://github.com/open-webui/open-webui/blob/dd63cdd5ee1124ca10ac73bdea8fae7744dc5be5/pyproject.toml#L14)<br>and 1 more |
| jose | 6.2.14 | [package-lock.json:10277](https://github.com/open-webui/open-webui/blob/dd63cdd5ee1124ca10ac73bdea8fae7744dc5be5/package-lock.json#L10277) |
| joserfc | 1.7.7 | [backend/requirements-slim.txt:22](https://github.com/open-webui/open-webui/blob/dd63cdd5ee1124ca10ac73bdea8fae7744dc5be5/backend/requirements-slim.txt#L22)<br>[backend/requirements.txt:17](https://github.com/open-webui/open-webui/blob/dd63cdd5ee1124ca10ac73bdea8fae7744dc5be5/backend/requirements.txt#L17)<br>[pyproject.toml:25](https://github.com/open-webui/open-webui/blob/dd63cdd5ee1124ca10ac73bdea8fae7744dc5be5/pyproject.toml#L25)<br>and 1 more |
| js-sha256 | 0.10.1 | [package-lock.json:10287](https://github.com/open-webui/open-webui/blob/dd63cdd5ee1124ca10ac73bdea8fae7744dc5be5/package-lock.json#L10287) |
| k256 | 0.13.4 | [crypto/encryption/Cargo.lock:798](https://github.com/open-webui/open-webui/blob/dd63cdd5ee1124ca10ac73bdea8fae7744dc5be5/crypto/encryption/Cargo.lock#L798) |
| keccak | 0.2.2 | [crypto/encryption/Cargo.lock:808](https://github.com/open-webui/open-webui/blob/dd63cdd5ee1124ca10ac73bdea8fae7744dc5be5/crypto/encryption/Cargo.lock#L808) |
| libcrux-kem | 0.0.9 | [crypto/encryption/Cargo.lock:937](https://github.com/open-webui/open-webui/blob/dd63cdd5ee1124ca10ac73bdea8fae7744dc5be5/crypto/encryption/Cargo.lock#L937) |
| libcrux-ml-kem | 0.0.10 | [crypto/encryption/Cargo.lock:962](https://github.com/open-webui/open-webui/blob/dd63cdd5ee1124ca10ac73bdea8fae7744dc5be5/crypto/encryption/Cargo.lock#L962) |
| ml-dsa | 0.1.1 | [crypto/encryption/Cargo.lock:1081](https://github.com/open-webui/open-webui/blob/dd63cdd5ee1124ca10ac73bdea8fae7744dc5be5/crypto/encryption/Cargo.lock#L1081) |
| ml-kem | 0.3.2 | [crypto/encryption/Cargo.lock:1097](https://github.com/open-webui/open-webui/blob/dd63cdd5ee1124ca10ac73bdea8fae7744dc5be5/crypto/encryption/Cargo.lock#L1097) |
| p256 | 0.13.2 | [crypto/encryption/Cargo.lock:1286](https://github.com/open-webui/open-webui/blob/dd63cdd5ee1124ca10ac73bdea8fae7744dc5be5/crypto/encryption/Cargo.lock#L1286) |
| p384 | 0.13.1 | [crypto/encryption/Cargo.lock:1298](https://github.com/open-webui/open-webui/blob/dd63cdd5ee1124ca10ac73bdea8fae7744dc5be5/crypto/encryption/Cargo.lock#L1298) |
| pkcs8 | 0.10.2 | [crypto/encryption/Cargo.lock:1331](https://github.com/open-webui/open-webui/blob/dd63cdd5ee1124ca10ac73bdea8fae7744dc5be5/crypto/encryption/Cargo.lock#L1331) |
| pkcs8 | 0.11.0 | [crypto/encryption/Cargo.lock:1341](https://github.com/open-webui/open-webui/blob/dd63cdd5ee1124ca10ac73bdea8fae7744dc5be5/crypto/encryption/Cargo.lock#L1341) |
| poly1305 | 0.8.0 | [crypto/encryption/Cargo.lock:1357](https://github.com/open-webui/open-webui/blob/dd63cdd5ee1124ca10ac73bdea8fae7744dc5be5/crypto/encryption/Cargo.lock#L1357) |
| polyval | 0.6.2 | [crypto/encryption/Cargo.lock:1368](https://github.com/open-webui/open-webui/blob/dd63cdd5ee1124ca10ac73bdea8fae7744dc5be5/crypto/encryption/Cargo.lock#L1368) |
| primeorder | 0.13.6 | [crypto/encryption/Cargo.lock:1399](https://github.com/open-webui/open-webui/blob/dd63cdd5ee1124ca10ac73bdea8fae7744dc5be5/crypto/encryption/Cargo.lock#L1399) |
| pyca/cryptography | 48.0.1 | [backend/requirements-slim.txt:15](https://github.com/open-webui/open-webui/blob/dd63cdd5ee1124ca10ac73bdea8fae7744dc5be5/backend/requirements-slim.txt#L15)<br>[backend/requirements.txt:10](https://github.com/open-webui/open-webui/blob/dd63cdd5ee1124ca10ac73bdea8fae7744dc5be5/backend/requirements.txt#L10)<br>[pyproject.toml:18](https://github.com/open-webui/open-webui/blob/dd63cdd5ee1124ca10ac73bdea8fae7744dc5be5/pyproject.toml#L18)<br>and 1 more |
| PyJWT | 2.15.1 | [backend/requirements-slim.txt:20](https://github.com/open-webui/open-webui/blob/dd63cdd5ee1124ca10ac73bdea8fae7744dc5be5/backend/requirements-slim.txt#L20)<br>[backend/requirements.txt:15](https://github.com/open-webui/open-webui/blob/dd63cdd5ee1124ca10ac73bdea8fae7744dc5be5/backend/requirements.txt#L15)<br>[pyproject.toml:23](https://github.com/open-webui/open-webui/blob/dd63cdd5ee1124ca10ac73bdea8fae7744dc5be5/pyproject.toml#L23)<br>and 1 more |
| sha2 | 0.10.9 | [crypto/encryption/Cargo.lock:1653](https://github.com/open-webui/open-webui/blob/dd63cdd5ee1124ca10ac73bdea8fae7744dc5be5/crypto/encryption/Cargo.lock#L1653) |
| sha2 | 0.11.1 | [crypto/encryption/Cargo.lock:1664](https://github.com/open-webui/open-webui/blob/dd63cdd5ee1124ca10ac73bdea8fae7744dc5be5/crypto/encryption/Cargo.lock#L1664) |
| sha3 | 0.11.0 | [crypto/encryption/Cargo.lock:1675](https://github.com/open-webui/open-webui/blob/dd63cdd5ee1124ca10ac73bdea8fae7744dc5be5/crypto/encryption/Cargo.lock#L1675) |
| sha3 | 0.12.0 | [crypto/encryption/Cargo.lock:1685](https://github.com/open-webui/open-webui/blob/dd63cdd5ee1124ca10ac73bdea8fae7744dc5be5/crypto/encryption/Cargo.lock#L1685) |
| sshpk | 1.18.0 | [package-lock.json:14005](https://github.com/open-webui/open-webui/blob/dd63cdd5ee1124ca10ac73bdea8fae7744dc5be5/package-lock.json#L14005) |
| tweetnacl | 0.14.5 | [package-lock.json:14800](https://github.com/open-webui/open-webui/blob/dd63cdd5ee1124ca10ac73bdea8fae7744dc5be5/package-lock.json#L14800) |
| x-wing | 0.1.1 | [crypto/encryption/Cargo.lock:1949](https://github.com/open-webui/open-webui/blob/dd63cdd5ee1124ca10ac73bdea8fae7744dc5be5/crypto/encryption/Cargo.lock#L1949) |
| x25519-dalek | 2.0.1 | [crypto/encryption/Cargo.lock:1962](https://github.com/open-webui/open-webui/blob/dd63cdd5ee1124ca10ac73bdea8fae7744dc5be5/crypto/encryption/Cargo.lock#L1962) |
| x25519-dalek | 3.0.0 | [crypto/encryption/Cargo.lock:1974](https://github.com/open-webui/open-webui/blob/dd63cdd5ee1124ca10ac73bdea8fae7744dc5be5/crypto/encryption/Cargo.lock#L1974) |
| xmlsec | 1.3.18 | [uv.lock:4769](https://github.com/open-webui/open-webui/blob/dd63cdd5ee1124ca10ac73bdea8fae7744dc5be5/uv.lock#L4769) |

See [about these files](../../../README.md#about-these-files).
