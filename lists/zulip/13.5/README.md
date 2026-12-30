# Zulip 13.5

The cryptography in the source of [Zulip](https://github.com/zulip/zulip) 13.5, listed with [qnsqy-cbom](https://github.com/quantumsequrity/qnsqy-cbom) 1.2.0 on 30 December 2026.

**[zulip.cbom.json](zulip.cbom.json)** is the list as a CycloneDX 1.7 file. The tables below leave out tests and documentation. The file has these places too, and also 32 public keys and `Unknown (XSalsa20)`, which the tables do not show.

Make it yourself:

```
git clone --depth 1 --branch 13.5 https://github.com/zulip/zulip
npx qnsqy-cbom scan zulip --target-name Zulip --target-version 13.5 --output zulip.cbom.json
```

## Algorithms

| Algorithm | Where |
|---|---|
| AES-128-GCM | [puppet/zulip/templates/nginx.conf.template.erb:55](https://github.com/zulip/zulip/blob/64fa112d55f151116fdddbfc2d11c62925195c46/puppet/zulip/templates/nginx.conf.template.erb#L55) |
| AES-256-GCM | [puppet/zulip/templates/nginx.conf.template.erb:55](https://github.com/zulip/zulip/blob/64fa112d55f151116fdddbfc2d11c62925195c46/puppet/zulip/templates/nginx.conf.template.erb#L55)<br>[web/src/portico/desktop-login.ts:9](https://github.com/zulip/zulip/blob/64fa112d55f151116fdddbfc2d11c62925195c46/web/src/portico/desktop-login.ts#L9) |
| AES-GCM | [web/src/portico/desktop-login.ts:26](https://github.com/zulip/zulip/blob/64fa112d55f151116fdddbfc2d11c62925195c46/web/src/portico/desktop-login.ts#L26)<br>[zerver/views/auth.py:515](https://github.com/zulip/zulip/blob/64fa112d55f151116fdddbfc2d11c62925195c46/zerver/views/auth.py#L515) |
| ChaCha20-Poly1305 | [puppet/zulip/templates/nginx.conf.template.erb:55](https://github.com/zulip/zulip/blob/64fa112d55f151116fdddbfc2d11c62925195c46/puppet/zulip/templates/nginx.conf.template.erb#L55) |
| ECDHE | [puppet/zulip/templates/nginx.conf.template.erb:55](https://github.com/zulip/zulip/blob/64fa112d55f151116fdddbfc2d11c62925195c46/puppet/zulip/templates/nginx.conf.template.erb#L55) |
| ECDSA | [puppet/zulip/templates/nginx.conf.template.erb:55](https://github.com/zulip/zulip/blob/64fa112d55f151116fdddbfc2d11c62925195c46/puppet/zulip/templates/nginx.conf.template.erb#L55) |
| ECDSA-P-256 | [puppet/kandra/files/github.keys:2](https://github.com/zulip/zulip/blob/64fa112d55f151116fdddbfc2d11c62925195c46/puppet/kandra/files/github.keys#L2) |
| Ed25519 | [puppet/kandra/files/github.keys:1](https://github.com/zulip/zulip/blob/64fa112d55f151116fdddbfc2d11c62925195c46/puppet/kandra/files/github.keys#L1) |
| FFDH-ffdhe2048 | [puppet/zulip/files/nginx/dhparam.pem:1](https://github.com/zulip/zulip/blob/64fa112d55f151116fdddbfc2d11c62925195c46/puppet/zulip/files/nginx/dhparam.pem#L1) |
| FFDHE | [puppet/zulip/templates/nginx.conf.template.erb:55](https://github.com/zulip/zulip/blob/64fa112d55f151116fdddbfc2d11c62925195c46/puppet/zulip/templates/nginx.conf.template.erb#L55) |
| HMAC | [zerver/lib/webhooks/common.py:344](https://github.com/zulip/zulip/blob/64fa112d55f151116fdddbfc2d11c62925195c46/zerver/lib/webhooks/common.py#L344) |
| HMAC-SHA-1 | [zerver/lib/camo.py:12](https://github.com/zulip/zulip/blob/64fa112d55f151116fdddbfc2d11c62925195c46/zerver/lib/camo.py#L12) |
| HMAC-SHA-256 | [zerver/openapi/zulip.yaml:143](https://github.com/zulip/zulip/blob/64fa112d55f151116fdddbfc2d11c62925195c46/zerver/openapi/zulip.yaml#L143) |
| MD5 | [zerver/lib/avatar_hash.py:15](https://github.com/zulip/zulip/blob/64fa112d55f151116fdddbfc2d11c62925195c46/zerver/lib/avatar_hash.py#L15) |
| Poly1305 | [zerver/lib/push_notifications.py:1508](https://github.com/zulip/zulip/blob/64fa112d55f151116fdddbfc2d11c62925195c46/zerver/lib/push_notifications.py#L1508)<br>[zilencer/views.py:611](https://github.com/zulip/zulip/blob/64fa112d55f151116fdddbfc2d11c62925195c46/zilencer/views.py#L611) |
| RSA-2048 | [scripts/setup/apt-repos/zulip/apache-arrow-keyring.gpg](https://github.com/zulip/zulip/blob/64fa112d55f151116fdddbfc2d11c62925195c46/scripts/setup/apt-repos/zulip/apache-arrow-keyring.gpg) |
| RSA-3072 | [puppet/kandra/files/github.keys:3](https://github.com/zulip/zulip/blob/64fa112d55f151116fdddbfc2d11c62925195c46/puppet/kandra/files/github.keys#L3) |
| RSA-4096 | [scripts/setup/apt-repos/zulip/apache-arrow-keyring.gpg](https://github.com/zulip/zulip/blob/64fa112d55f151116fdddbfc2d11c62925195c46/scripts/setup/apt-repos/zulip/apache-arrow-keyring.gpg) |
| RSA-PKCS1-1.5 | [puppet/zulip/templates/nginx.conf.template.erb:55](https://github.com/zulip/zulip/blob/64fa112d55f151116fdddbfc2d11c62925195c46/puppet/zulip/templates/nginx.conf.template.erb#L55) |
| RSA-PKCS1-1.5-2048 | [scripts/setup/apt-repos/zulip/apache-arrow-keyring.gpg](https://github.com/zulip/zulip/blob/64fa112d55f151116fdddbfc2d11c62925195c46/scripts/setup/apt-repos/zulip/apache-arrow-keyring.gpg)<br>[scripts/setup/apt-repos/ksplice/ksplice.asc:1](https://github.com/zulip/zulip/blob/64fa112d55f151116fdddbfc2d11c62925195c46/scripts/setup/apt-repos/ksplice/ksplice.asc#L1) |
| RSA-PKCS1-1.5-4096 | [scripts/setup/apt-repos/ksplice/ksplice.asc:1](https://github.com/zulip/zulip/blob/64fa112d55f151116fdddbfc2d11c62925195c46/scripts/setup/apt-repos/ksplice/ksplice.asc#L1)<br>[scripts/setup/apt-repos/teleport/teleport-pubkey.asc:1](https://github.com/zulip/zulip/blob/64fa112d55f151116fdddbfc2d11c62925195c46/scripts/setup/apt-repos/teleport/teleport-pubkey.asc#L1)<br>[scripts/setup/apt-repos/zulip/apache-arrow-keyring.gpg](https://github.com/zulip/zulip/blob/64fa112d55f151116fdddbfc2d11c62925195c46/scripts/setup/apt-repos/zulip/apache-arrow-keyring.gpg)<br>and 4 more |
| SHA-1 | [scripts/lib/puppet_cache.py:31](https://github.com/zulip/zulip/blob/64fa112d55f151116fdddbfc2d11c62925195c46/scripts/lib/puppet_cache.py#L31)<br>[scripts/lib/zulip_tools.py:386](https://github.com/zulip/zulip/blob/64fa112d55f151116fdddbfc2d11c62925195c46/scripts/lib/zulip_tools.py#L386)<br>[scripts/lib/zulip_tools.py:459](https://github.com/zulip/zulip/blob/64fa112d55f151116fdddbfc2d11c62925195c46/scripts/lib/zulip_tools.py#L459)<br>and 18 more |
| SHA-256 | [analytics/management/commands/update_analytics_counts.py:94](https://github.com/zulip/zulip/blob/64fa112d55f151116fdddbfc2d11c62925195c46/analytics/management/commands/update_analytics_counts.py#L94)<br>[puppet/kandra/files/install-aws-cli:35](https://github.com/zulip/zulip/blob/64fa112d55f151116fdddbfc2d11c62925195c46/puppet/kandra/files/install-aws-cli#L35)<br>[scripts/lib/build-pgroonga:12](https://github.com/zulip/zulip/blob/64fa112d55f151116fdddbfc2d11c62925195c46/scripts/lib/build-pgroonga#L12)<br>and 30 more |
| SHA-512 | [zerver/migrations/0617_remove_prefix_from_archived_streams.py:17](https://github.com/zulip/zulip/blob/64fa112d55f151116fdddbfc2d11c62925195c46/zerver/migrations/0617_remove_prefix_from_archived_streams.py#L17) |
| x25519 | [scripts/setup/generate_secrets.py:195](https://github.com/zulip/zulip/blob/64fa112d55f151116fdddbfc2d11c62925195c46/scripts/setup/generate_secrets.py#L195)<br>[zilencer/management/commands/manage_push_registration_encryption_keys.py:56](https://github.com/zulip/zulip/blob/64fa112d55f151116fdddbfc2d11c62925195c46/zilencer/management/commands/manage_push_registration_encryption_keys.py#L56)<br>[zilencer/views.py:610](https://github.com/zulip/zulip/blob/64fa112d55f151116fdddbfc2d11c62925195c46/zilencer/views.py#L610)<br>and 1 more |

## Chosen at run time

The list has the place of each of these calls. Most often the algorithm comes from a variable, a setting or a key. In the file they stand under "Unknown (chosen at run time)".

| Call | Where |
|---|---|
| `jwt.decode` | [zerver/views/auth.py:646](https://github.com/zulip/zulip/blob/64fa112d55f151116fdddbfc2d11c62925195c46/zerver/views/auth.py#L646) |

## Settings of TLS and other protocols

| Protocol | Set in | Where |
|---|---|---|
| PostgreSQL client authentication | settings file | [puppet/kandra/files/postgresql/pg_hba.conf:102](https://github.com/zulip/zulip/blob/64fa112d55f151116fdddbfc2d11c62925195c46/puppet/kandra/files/postgresql/pg_hba.conf#L102) |
| TLS | code | [zerver/lib/queue.py:88](https://github.com/zulip/zulip/blob/64fa112d55f151116fdddbfc2d11c62925195c46/zerver/lib/queue.py#L88)<br>[zerver/management/commands/email_server.py:59](https://github.com/zulip/zulip/blob/64fa112d55f151116fdddbfc2d11c62925195c46/zerver/management/commands/email_server.py#L59) |
| TLS 1.2 and 1.3 | nginx | [puppet/zulip/templates/nginx.conf.template.erb:52](https://github.com/zulip/zulip/blob/64fa112d55f151116fdddbfc2d11c62925195c46/puppet/zulip/templates/nginx.conf.template.erb#L52) |

## Libraries of cryptography

| Library | Version | Where |
|---|---|---|
| @noble/hashes | 1.8.0 | [pnpm-lock.yaml:2845](https://github.com/zulip/zulip/blob/64fa112d55f151116fdddbfc2d11c62925195c46/pnpm-lock.yaml#L2845) |
| @peculiar/x509 | 1.14.3 | [pnpm-lock.yaml:2989](https://github.com/zulip/zulip/blob/64fa112d55f151116fdddbfc2d11c62925195c46/pnpm-lock.yaml#L2989) |
| argon2-cffi | 25.1.0 | [uv.lock:315](https://github.com/zulip/zulip/blob/64fa112d55f151116fdddbfc2d11c62925195c46/uv.lock#L315) |
| argon2-cffi-bindings | 26.1.0 | [uv.lock:327](https://github.com/zulip/zulip/blob/64fa112d55f151116fdddbfc2d11c62925195c46/uv.lock#L327) |
| blueimp-md5 | 2.19.0 | [pnpm-lock.yaml:4267](https://github.com/zulip/zulip/blob/64fa112d55f151116fdddbfc2d11c62925195c46/pnpm-lock.yaml#L4267) |
| pkijs | 3.4.1 | [pnpm-lock.yaml:7961](https://github.com/zulip/zulip/blob/64fa112d55f151116fdddbfc2d11c62925195c46/pnpm-lock.yaml#L7961) |
| pyca/cryptography | 50.0.2 | [uv.lock:1443](https://github.com/zulip/zulip/blob/64fa112d55f151116fdddbfc2d11c62925195c46/uv.lock#L1443) |
| PyJWT | 2.15.1 | [uv.lock:4675](https://github.com/zulip/zulip/blob/64fa112d55f151116fdddbfc2d11c62925195c46/uv.lock#L4675) |
| PyNaCl | 1.6.2 | [uv.lock:4763](https://github.com/zulip/zulip/blob/64fa112d55f151116fdddbfc2d11c62925195c46/uv.lock#L4763) |
| pyOpenSSL | 26.4.0 | [uv.lock:4809](https://github.com/zulip/zulip/blob/64fa112d55f151116fdddbfc2d11c62925195c46/uv.lock#L4809) |
| selfsigned | 5.5.0 | [pnpm-lock.yaml:9056](https://github.com/zulip/zulip/blob/64fa112d55f151116fdddbfc2d11c62925195c46/pnpm-lock.yaml#L9056) |
| xmlsec | 1.3.17 | [uv.lock:6798](https://github.com/zulip/zulip/blob/64fa112d55f151116fdddbfc2d11c62925195c46/uv.lock#L6798) |

See [about these files](../../../README.md#about-these-files).
