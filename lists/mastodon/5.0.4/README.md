# Mastodon 5.0.4

The cryptography in the source of [Mastodon](https://github.com/mastodon/mastodon) 5.0.4, listed with [qnsqy-cbom](https://github.com/quantumsequrity/qnsqy-cbom) 1.2.0 on 30 December 2026.

**[mastodon.cbom.json](mastodon.cbom.json)** is the list as a CycloneDX 1.7 file. The tables below leave out tests. The file has these places, too.

Make it yourself:

```
git clone --depth 1 --branch v5.0.4 https://github.com/mastodon/mastodon
npx qnsqy-cbom scan mastodon --target-name Mastodon --target-version 5.0.4 --output mastodon.cbom.json
```

## Algorithms

| Algorithm | Where |
|---|---|
| AES-128-GCM | [dist/nginx.conf:43](https://github.com/mastodon/mastodon/blob/ba8e15a133d7c6f9561ef3ae6345fe3e3f840400/dist/nginx.conf#L43) |
| AES-256-GCM | [dist/nginx.conf:43](https://github.com/mastodon/mastodon/blob/ba8e15a133d7c6f9561ef3ae6345fe3e3f840400/dist/nginx.conf#L43)<br>[db/post_migrate/20240307180905_migrate_devise_two_factor_secrets.rb:35](https://github.com/mastodon/mastodon/blob/ba8e15a133d7c6f9561ef3ae6345fe3e3f840400/db/post_migrate/20240307180905_migrate_devise_two_factor_secrets.rb#L35) |
| ChaCha20-Poly1305 | [dist/nginx.conf:43](https://github.com/mastodon/mastodon/blob/ba8e15a133d7c6f9561ef3ae6345fe3e3f840400/dist/nginx.conf#L43) |
| ECDHE | [dist/nginx.conf:43](https://github.com/mastodon/mastodon/blob/ba8e15a133d7c6f9561ef3ae6345fe3e3f840400/dist/nginx.conf#L43) |
| ECDSA | [dist/nginx.conf:43](https://github.com/mastodon/mastodon/blob/ba8e15a133d7c6f9561ef3ae6345fe3e3f840400/dist/nginx.conf#L43) |
| ECDSA-P-256-SHA-256 | [app/lib/web_push_request.rb:60](https://github.com/mastodon/mastodon/blob/ba8e15a133d7c6f9561ef3ae6345fe3e3f840400/app/lib/web_push_request.rb#L60) |
| FFDHE | [dist/nginx.conf:43](https://github.com/mastodon/mastodon/blob/ba8e15a133d7c6f9561ef3ae6345fe3e3f840400/dist/nginx.conf#L43) |
| HMAC-SHA-256 | [app/workers/webhooks/delivery_worker.rb:35](https://github.com/mastodon/mastodon/blob/ba8e15a133d7c6f9561ef3ae6345fe3e3f840400/app/workers/webhooks/delivery_worker.rb#L35) |
| MD5 | [app/controllers/api/v2/search_controller.rb:49](https://github.com/mastodon/mastodon/blob/ba8e15a133d7c6f9561ef3ae6345fe3e3f840400/app/controllers/api/v2/search_controller.rb#L49)<br>[app/models/setting.rb:68](https://github.com/mastodon/mastodon/blob/ba8e15a133d7c6f9561ef3ae6345fe3e3f840400/app/models/setting.rb#L68)<br>[app/workers/fasp/account_search_worker.rb:9](https://github.com/mastodon/mastodon/blob/ba8e15a133d7c6f9561ef3ae6345fe3e3f840400/app/workers/fasp/account_search_worker.rb#L9) |
| PBKDF2-SHA-1 | [db/post_migrate/20240307180905_migrate_devise_two_factor_secrets.rb:44](https://github.com/mastodon/mastodon/blob/ba8e15a133d7c6f9561ef3ae6345fe3e3f840400/db/post_migrate/20240307180905_migrate_devise_two_factor_secrets.rb#L44) |
| RSA | [app/lib/multibase.rb:56](https://github.com/mastodon/mastodon/blob/ba8e15a133d7c6f9561ef3ae6345fe3e3f840400/app/lib/multibase.rb#L56)<br>[app/models/keypair.rb:62](https://github.com/mastodon/mastodon/blob/ba8e15a133d7c6f9561ef3ae6345fe3e3f840400/app/models/keypair.rb#L62) |
| RSA-2048 | [app/models/account.rb:578](https://github.com/mastodon/mastodon/blob/ba8e15a133d7c6f9561ef3ae6345fe3e3f840400/app/models/account.rb#L578)<br>[db/migrate/20190715164535_add_instance_actor.rb:13](https://github.com/mastodon/mastodon/blob/ba8e15a133d7c6f9561ef3ae6345fe3e3f840400/db/migrate/20190715164535_add_instance_actor.rb#L13)<br>[lib/mastodon/cli/accounts.rb:610](https://github.com/mastodon/mastodon/blob/ba8e15a133d7c6f9561ef3ae6345fe3e3f840400/lib/mastodon/cli/accounts.rb#L610) |
| RSA-PKCS1-1.5 | [dist/nginx.conf:43](https://github.com/mastodon/mastodon/blob/ba8e15a133d7c6f9561ef3ae6345fe3e3f840400/dist/nginx.conf#L43) |
| SHA-256 | [app/helpers/theme_helper.rb:106](https://github.com/mastodon/mastodon/blob/ba8e15a133d7c6f9561ef3ae6345fe3e3f840400/app/helpers/theme_helper.rb#L106)<br>[app/lib/activitypub/linked_data_signature.rb:34](https://github.com/mastodon/mastodon/blob/ba8e15a133d7c6f9561ef3ae6345fe3e3f840400/app/lib/activitypub/linked_data_signature.rb#L34)<br>[app/lib/activitypub/linked_data_signature.rb:53](https://github.com/mastodon/mastodon/blob/ba8e15a133d7c6f9561ef3ae6345fe3e3f840400/app/lib/activitypub/linked_data_signature.rb#L53)<br>and 19 more |
| SHA-384 | [config/vite/plugin-assets-manifest.mts:57](https://github.com/mastodon/mastodon/blob/ba8e15a133d7c6f9561ef3ae6345fe3e3f840400/config/vite/plugin-assets-manifest.mts#L57) |

## TLS settings

| Protocol | Set in | Where |
|---|---|---|
| TLS 1.2 and 1.3 | nginx | [dist/nginx.conf:39](https://github.com/mastodon/mastodon/blob/ba8e15a133d7c6f9561ef3ae6345fe3e3f840400/dist/nginx.conf#L39) |

## Libraries of cryptography

| Library | Version | Where |
|---|---|---|
| bcrypt-ruby | 3.1.22 | [Gemfile.lock:126](https://github.com/mastodon/mastodon/blob/ba8e15a133d7c6f9561ef3ae6345fe3e3f840400/Gemfile.lock#L126) |
| hkdf | 0.3.0 | [Gemfile.lock:312](https://github.com/mastodon/mastodon/blob/ba8e15a133d7c6f9561ef3ae6345fe3e3f840400/Gemfile.lock#L312) |
| json-jwt | 1.17.2 | [Gemfile.lock:361](https://github.com/mastodon/mastodon/blob/ba8e15a133d7c6f9561ef3ae6345fe3e3f840400/Gemfile.lock#L361) |
| Ruby OpenSSL | 4.0.2 | [Gemfile.lock:508](https://github.com/mastodon/mastodon/blob/ba8e15a133d7c6f9561ef3ae6345fe3e3f840400/Gemfile.lock#L508) |
| ruby-jwt | 2.10.3 | [Gemfile.lock:383](https://github.com/mastodon/mastodon/blob/ba8e15a133d7c6f9561ef3ae6345fe3e3f840400/Gemfile.lock#L383) |

See [about these files](../../../README.md#about-these-files).
