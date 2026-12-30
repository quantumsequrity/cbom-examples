# Nginx Proxy Manager 2.17.1

The cryptography in the source of [Nginx Proxy Manager](https://github.com/NginxProxyManager/nginx-proxy-manager) 2.17.1, listed with [qnsqy-cbom](https://github.com/quantumsequrity/qnsqy-cbom) 1.2.0 on 30 December 2026.

**[nginx-proxy-manager.cbom.json](nginx-proxy-manager.cbom.json)** is the list as a CycloneDX 1.7 file. The tables below leave out tests and the description of the API. The file has these places, too.

Make it yourself:

```
git clone --depth 1 --branch v2.17.1 https://github.com/NginxProxyManager/nginx-proxy-manager
npx qnsqy-cbom scan nginx-proxy-manager --target-name "Nginx Proxy Manager" --target-version 2.17.1 --output nginx-proxy-manager.cbom.json
```

## Algorithms

| Algorithm | Where |
|---|---|
| AES-128-GCM | [docker/rootfs/etc/nginx/conf.d/include/ssl-ciphers.conf:3](https://github.com/NginxProxyManager/nginx-proxy-manager/blob/89c43f564422a78bd0732046b636cbcd5e566b03/docker/rootfs/etc/nginx/conf.d/include/ssl-ciphers.conf#L3) |
| AES-256-GCM | [docker/rootfs/etc/nginx/conf.d/include/ssl-ciphers.conf:3](https://github.com/NginxProxyManager/nginx-proxy-manager/blob/89c43f564422a78bd0732046b636cbcd5e566b03/docker/rootfs/etc/nginx/conf.d/include/ssl-ciphers.conf#L3) |
| bcrypt | [backend/internal/2fa.js:22](https://github.com/NginxProxyManager/nginx-proxy-manager/blob/89c43f564422a78bd0732046b636cbcd5e566b03/backend/internal/2fa.js#L22)<br>[backend/internal/2fa.js:227](https://github.com/NginxProxyManager/nginx-proxy-manager/blob/89c43f564422a78bd0732046b636cbcd5e566b03/backend/internal/2fa.js#L227)<br>[backend/models/auth.js:19](https://github.com/NginxProxyManager/nginx-proxy-manager/blob/89c43f564422a78bd0732046b636cbcd5e566b03/backend/models/auth.js#L19)<br>and 3 more |
| ChaCha20-Poly1305 | [docker/rootfs/etc/nginx/conf.d/include/ssl-ciphers.conf:3](https://github.com/NginxProxyManager/nginx-proxy-manager/blob/89c43f564422a78bd0732046b636cbcd5e566b03/docker/rootfs/etc/nginx/conf.d/include/ssl-ciphers.conf#L3) |
| ECDHE | [docker/rootfs/etc/nginx/conf.d/include/ssl-ciphers.conf:3](https://github.com/NginxProxyManager/nginx-proxy-manager/blob/89c43f564422a78bd0732046b636cbcd5e566b03/docker/rootfs/etc/nginx/conf.d/include/ssl-ciphers.conf#L3) |
| ECDSA | [docker/rootfs/etc/nginx/conf.d/include/ssl-ciphers.conf:3](https://github.com/NginxProxyManager/nginx-proxy-manager/blob/89c43f564422a78bd0732046b636cbcd5e566b03/docker/rootfs/etc/nginx/conf.d/include/ssl-ciphers.conf#L3) |
| FFDHE | [docker/rootfs/etc/nginx/conf.d/include/ssl-ciphers.conf:3](https://github.com/NginxProxyManager/nginx-proxy-manager/blob/89c43f564422a78bd0732046b636cbcd5e566b03/docker/rootfs/etc/nginx/conf.d/include/ssl-ciphers.conf#L3) |
| RSA-2048 | [backend/lib/config.js:138](https://github.com/NginxProxyManager/nginx-proxy-manager/blob/89c43f564422a78bd0732046b636cbcd5e566b03/backend/lib/config.js#L138) |
| RSA-PKCS1-1.5 | [docker/rootfs/etc/nginx/conf.d/include/ssl-ciphers.conf:3](https://github.com/NginxProxyManager/nginx-proxy-manager/blob/89c43f564422a78bd0732046b636cbcd5e566b03/docker/rootfs/etc/nginx/conf.d/include/ssl-ciphers.conf#L3) |
| RSA-PKCS1-1.5-SHA-256 | [backend/models/token.js:36](https://github.com/NginxProxyManager/nginx-proxy-manager/blob/89c43f564422a78bd0732046b636cbcd5e566b03/backend/models/token.js#L36)<br>[backend/models/token.js:63](https://github.com/NginxProxyManager/nginx-proxy-manager/blob/89c43f564422a78bd0732046b636cbcd5e566b03/backend/models/token.js#L63) |
| SHA-256 | [backend/lib/express/rate-limit.js:81](https://github.com/NginxProxyManager/nginx-proxy-manager/blob/89c43f564422a78bd0732046b636cbcd5e566b03/backend/lib/express/rate-limit.js#L81) |

## TLS settings

| Protocol | Set in | Where |
|---|---|---|
| TLS 1.2 and 1.3 | nginx | [docker/rootfs/etc/nginx/conf.d/include/ssl-ciphers.conf:2](https://github.com/NginxProxyManager/nginx-proxy-manager/blob/89c43f564422a78bd0732046b636cbcd5e566b03/docker/rootfs/etc/nginx/conf.d/include/ssl-ciphers.conf#L2) |

## Libraries of cryptography

| Library | Version | Where |
|---|---|---|
| @noble/hashes | 2.4.0 | [backend/yarn.lock:109](https://github.com/NginxProxyManager/nginx-proxy-manager/blob/89c43f564422a78bd0732046b636cbcd5e566b03/backend/yarn.lock#L109) |
| bcrypt | 6.0.0 | [backend/yarn.lock:348](https://github.com/NginxProxyManager/nginx-proxy-manager/blob/89c43f564422a78bd0732046b636cbcd5e566b03/backend/yarn.lock#L348) |
| blueimp-md5 | 2.19.0 | [backend/yarn.lock:384](https://github.com/NginxProxyManager/nginx-proxy-manager/blob/89c43f564422a78bd0732046b636cbcd5e566b03/backend/yarn.lock#L384) |
| jsonwebtoken | 9.0.3 | [backend/yarn.lock:1246](https://github.com/NginxProxyManager/nginx-proxy-manager/blob/89c43f564422a78bd0732046b636cbcd5e566b03/backend/yarn.lock#L1246) |
| jwa | 2.0.1 | [backend/yarn.lock:1262](https://github.com/NginxProxyManager/nginx-proxy-manager/blob/89c43f564422a78bd0732046b636cbcd5e566b03/backend/yarn.lock#L1262) |
| jws | 4.0.1 | [backend/yarn.lock:1271](https://github.com/NginxProxyManager/nginx-proxy-manager/blob/89c43f564422a78bd0732046b636cbcd5e566b03/backend/yarn.lock#L1271) |
| node-rsa | 2.0.0 | [backend/yarn.lock:1549](https://github.com/NginxProxyManager/nginx-proxy-manager/blob/89c43f564422a78bd0732046b636cbcd5e566b03/backend/yarn.lock#L1549) |

See [about these files](../../../README.md#about-these-files).
