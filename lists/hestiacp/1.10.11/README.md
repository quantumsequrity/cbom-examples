# HestiaCP 1.10.11

The cryptography in the source of [HestiaCP](https://github.com/hestiacp/hestiacp) 1.10.11, listed with [qnsqy-cbom](https://github.com/quantumsequrity/qnsqy-cbom) 1.2.0 on 30 December 2026.

**[hestiacp.cbom.json](hestiacp.cbom.json)** is the list as a CycloneDX 1.7 file. The tables below leave out tests and the folder `.github`. The file has these places too, and also 2 public keys, which the tables do not show.

Make it yourself:

```
git clone --depth 1 --branch 1.10.11 https://github.com/hestiacp/hestiacp
npx qnsqy-cbom scan hestiacp --target-name HestiaCP --target-version 1.10.11 --output hestiacp.cbom.json
```

## Algorithms

| Algorithm | Where |
|---|---|
| AES-128-CBC | [install/common/dovecot/2.3/conf.d/10-ssl.conf:2](https://github.com/hestiacp/hestiacp/blob/7f61ab55ac505503bb0ef685b8a920ad83094694/install/common/dovecot/2.3/conf.d/10-ssl.conf#L2)<br>[install/common/dovecot/2.4/conf.d/10-ssl.conf:6](https://github.com/hestiacp/hestiacp/blob/7f61ab55ac505503bb0ef685b8a920ad83094694/install/common/dovecot/2.4/conf.d/10-ssl.conf#L6)<br>[install/deb/nginx/nginx.conf:85](https://github.com/hestiacp/hestiacp/blob/7f61ab55ac505503bb0ef685b8a920ad83094694/install/deb/nginx/nginx.conf#L85)<br>and 2 more |
| AES-128-GCM | [install/common/dovecot/2.3/conf.d/10-ssl.conf:2](https://github.com/hestiacp/hestiacp/blob/7f61ab55ac505503bb0ef685b8a920ad83094694/install/common/dovecot/2.3/conf.d/10-ssl.conf#L2)<br>[install/common/dovecot/2.4/conf.d/10-ssl.conf:6](https://github.com/hestiacp/hestiacp/blob/7f61ab55ac505503bb0ef685b8a920ad83094694/install/common/dovecot/2.4/conf.d/10-ssl.conf#L6)<br>[install/deb/nginx/nginx.conf:85](https://github.com/hestiacp/hestiacp/blob/7f61ab55ac505503bb0ef685b8a920ad83094694/install/deb/nginx/nginx.conf#L85)<br>and 4 more |
| AES-256-CBC | [install/common/dovecot/2.3/conf.d/10-ssl.conf:2](https://github.com/hestiacp/hestiacp/blob/7f61ab55ac505503bb0ef685b8a920ad83094694/install/common/dovecot/2.3/conf.d/10-ssl.conf#L2)<br>[install/common/dovecot/2.4/conf.d/10-ssl.conf:6](https://github.com/hestiacp/hestiacp/blob/7f61ab55ac505503bb0ef685b8a920ad83094694/install/common/dovecot/2.4/conf.d/10-ssl.conf#L6)<br>[install/deb/nginx/nginx.conf:85](https://github.com/hestiacp/hestiacp/blob/7f61ab55ac505503bb0ef685b8a920ad83094694/install/deb/nginx/nginx.conf#L85)<br>and 2 more |
| AES-256-GCM | [install/common/dovecot/2.3/conf.d/10-ssl.conf:2](https://github.com/hestiacp/hestiacp/blob/7f61ab55ac505503bb0ef685b8a920ad83094694/install/common/dovecot/2.3/conf.d/10-ssl.conf#L2)<br>[install/common/dovecot/2.4/conf.d/10-ssl.conf:6](https://github.com/hestiacp/hestiacp/blob/7f61ab55ac505503bb0ef685b8a920ad83094694/install/common/dovecot/2.4/conf.d/10-ssl.conf#L6)<br>[install/deb/nginx/nginx.conf:85](https://github.com/hestiacp/hestiacp/blob/7f61ab55ac505503bb0ef685b8a920ad83094694/install/deb/nginx/nginx.conf#L85)<br>and 4 more |
| bcrypt | [web/reset/index.php:47](https://github.com/hestiacp/hestiacp/blob/7f61ab55ac505503bb0ef685b8a920ad83094694/web/reset/index.php#L47)<br>[web/reset/index.php:48](https://github.com/hestiacp/hestiacp/blob/7f61ab55ac505503bb0ef685b8a920ad83094694/web/reset/index.php#L48) |
| ChaCha20-Poly1305 | [install/common/dovecot/2.3/conf.d/10-ssl.conf:2](https://github.com/hestiacp/hestiacp/blob/7f61ab55ac505503bb0ef685b8a920ad83094694/install/common/dovecot/2.3/conf.d/10-ssl.conf#L2)<br>[install/common/dovecot/2.4/conf.d/10-ssl.conf:6](https://github.com/hestiacp/hestiacp/blob/7f61ab55ac505503bb0ef685b8a920ad83094694/install/common/dovecot/2.4/conf.d/10-ssl.conf#L6)<br>[install/deb/nginx/nginx.conf:85](https://github.com/hestiacp/hestiacp/blob/7f61ab55ac505503bb0ef685b8a920ad83094694/install/deb/nginx/nginx.conf#L85)<br>and 4 more |
| ECDHE | [install/common/dovecot/2.3/conf.d/10-ssl.conf:2](https://github.com/hestiacp/hestiacp/blob/7f61ab55ac505503bb0ef685b8a920ad83094694/install/common/dovecot/2.3/conf.d/10-ssl.conf#L2)<br>[install/common/dovecot/2.4/conf.d/10-ssl.conf:6](https://github.com/hestiacp/hestiacp/blob/7f61ab55ac505503bb0ef685b8a920ad83094694/install/common/dovecot/2.4/conf.d/10-ssl.conf#L6)<br>[install/deb/nginx/nginx.conf:85](https://github.com/hestiacp/hestiacp/blob/7f61ab55ac505503bb0ef685b8a920ad83094694/install/deb/nginx/nginx.conf#L85)<br>and 3 more |
| ECDSA | [install/common/dovecot/2.3/conf.d/10-ssl.conf:2](https://github.com/hestiacp/hestiacp/blob/7f61ab55ac505503bb0ef685b8a920ad83094694/install/common/dovecot/2.3/conf.d/10-ssl.conf#L2)<br>[install/common/dovecot/2.4/conf.d/10-ssl.conf:6](https://github.com/hestiacp/hestiacp/blob/7f61ab55ac505503bb0ef685b8a920ad83094694/install/common/dovecot/2.4/conf.d/10-ssl.conf#L6)<br>[install/deb/nginx/nginx.conf:85](https://github.com/hestiacp/hestiacp/blob/7f61ab55ac505503bb0ef685b8a920ad83094694/install/deb/nginx/nginx.conf#L85)<br>and 3 more |
| FFDH-4096 | [install/deb/ssl/dhparam.pem:1](https://github.com/hestiacp/hestiacp/blob/7f61ab55ac505503bb0ef685b8a920ad83094694/install/deb/ssl/dhparam.pem#L1) |
| FFDHE | [install/common/dovecot/2.3/conf.d/10-ssl.conf:2](https://github.com/hestiacp/hestiacp/blob/7f61ab55ac505503bb0ef685b8a920ad83094694/install/common/dovecot/2.3/conf.d/10-ssl.conf#L2)<br>[install/common/dovecot/2.4/conf.d/10-ssl.conf:6](https://github.com/hestiacp/hestiacp/blob/7f61ab55ac505503bb0ef685b8a920ad83094694/install/common/dovecot/2.4/conf.d/10-ssl.conf#L6)<br>[install/deb/nginx/nginx.conf:85](https://github.com/hestiacp/hestiacp/blob/7f61ab55ac505503bb0ef685b8a920ad83094694/install/deb/nginx/nginx.conf#L85)<br>and 3 more |
| HMAC-SHA-256 | [install/common/dovecot/2.3/conf.d/10-ssl.conf:2](https://github.com/hestiacp/hestiacp/blob/7f61ab55ac505503bb0ef685b8a920ad83094694/install/common/dovecot/2.3/conf.d/10-ssl.conf#L2)<br>[install/common/dovecot/2.4/conf.d/10-ssl.conf:6](https://github.com/hestiacp/hestiacp/blob/7f61ab55ac505503bb0ef685b8a920ad83094694/install/common/dovecot/2.4/conf.d/10-ssl.conf#L6)<br>[install/deb/nginx/nginx.conf:85](https://github.com/hestiacp/hestiacp/blob/7f61ab55ac505503bb0ef685b8a920ad83094694/install/deb/nginx/nginx.conf#L85)<br>and 4 more |
| HMAC-SHA-384 | [install/common/dovecot/2.3/conf.d/10-ssl.conf:2](https://github.com/hestiacp/hestiacp/blob/7f61ab55ac505503bb0ef685b8a920ad83094694/install/common/dovecot/2.3/conf.d/10-ssl.conf#L2)<br>[install/common/dovecot/2.4/conf.d/10-ssl.conf:6](https://github.com/hestiacp/hestiacp/blob/7f61ab55ac505503bb0ef685b8a920ad83094694/install/common/dovecot/2.4/conf.d/10-ssl.conf#L6)<br>[install/deb/nginx/nginx.conf:85](https://github.com/hestiacp/hestiacp/blob/7f61ab55ac505503bb0ef685b8a920ad83094694/install/deb/nginx/nginx.conf#L85)<br>and 2 more |
| MD5 | [install/deb/postgresql/pg_hba.conf:5](https://github.com/hestiacp/hestiacp/blob/7f61ab55ac505503bb0ef685b8a920ad83094694/install/deb/postgresql/pg_hba.conf#L5)<br>[install/deb/postgresql/pg_hba.conf:8](https://github.com/hestiacp/hestiacp/blob/7f61ab55ac505503bb0ef685b8a920ad83094694/install/deb/postgresql/pg_hba.conf#L8)<br>[install/deb/postgresql/pg_hba.conf:11](https://github.com/hestiacp/hestiacp/blob/7f61ab55ac505503bb0ef685b8a920ad83094694/install/deb/postgresql/pg_hba.conf#L11)<br>and 5 more |
| RSA | [bin/v-add-mail-domain:150](https://github.com/hestiacp/hestiacp/blob/7f61ab55ac505503bb0ef685b8a920ad83094694/bin/v-add-mail-domain#L150)<br>[bin/v-add-mail-domain-dkim:63](https://github.com/hestiacp/hestiacp/blob/7f61ab55ac505503bb0ef685b8a920ad83094694/bin/v-add-mail-domain-dkim#L63) |
| RSA-4096 | [bin/v-add-letsencrypt-user:98](https://github.com/hestiacp/hestiacp/blob/7f61ab55ac505503bb0ef685b8a920ad83094694/bin/v-add-letsencrypt-user#L98)<br>[bin/v-generate-ssl-cert:130](https://github.com/hestiacp/hestiacp/blob/7f61ab55ac505503bb0ef685b8a920ad83094694/bin/v-generate-ssl-cert#L130) |
| RSA-PKCS1-1.5 | [install/common/dovecot/2.3/conf.d/10-ssl.conf:2](https://github.com/hestiacp/hestiacp/blob/7f61ab55ac505503bb0ef685b8a920ad83094694/install/common/dovecot/2.3/conf.d/10-ssl.conf#L2)<br>[install/common/dovecot/2.4/conf.d/10-ssl.conf:6](https://github.com/hestiacp/hestiacp/blob/7f61ab55ac505503bb0ef685b8a920ad83094694/install/common/dovecot/2.4/conf.d/10-ssl.conf#L6)<br>[install/deb/nginx/nginx.conf:85](https://github.com/hestiacp/hestiacp/blob/7f61ab55ac505503bb0ef685b8a920ad83094694/install/deb/nginx/nginx.conf#L85)<br>and 3 more |
| RSA-PKCS1-1.5-2048 | [install/deb/deb_signing.key:1](https://github.com/hestiacp/hestiacp/blob/7f61ab55ac505503bb0ef685b8a920ad83094694/install/deb/deb_signing.key#L1) |
| SHA-1 | [web/templates/pages/list_search.php:80](https://github.com/hestiacp/hestiacp/blob/7f61ab55ac505503bb0ef685b8a920ad83094694/web/templates/pages/list_search.php#L80) |
| SHA-256 | [bin/v-add-letsencrypt-domain:64](https://github.com/hestiacp/hestiacp/blob/7f61ab55ac505503bb0ef685b8a920ad83094694/bin/v-add-letsencrypt-domain#L64)<br>[bin/v-add-letsencrypt-domain:325](https://github.com/hestiacp/hestiacp/blob/7f61ab55ac505503bb0ef685b8a920ad83094694/bin/v-add-letsencrypt-domain#L325)<br>[bin/v-add-letsencrypt-user:46](https://github.com/hestiacp/hestiacp/blob/7f61ab55ac505503bb0ef685b8a920ad83094694/bin/v-add-letsencrypt-user#L46)<br>and 5 more |
| SHA-384 | [bin/v-add-user-composer:138](https://github.com/hestiacp/hestiacp/blob/7f61ab55ac505503bb0ef685b8a920ad83094694/bin/v-add-user-composer#L138) |

## Chosen at run time

The list has the place of each of these calls. Most often the algorithm comes from a variable, a setting or a key. In the file they stand under "Unknown (chosen at run time)".

| Call | Where |
|---|---|
| `crypt` | [bin/v-generate-password-hash:30](https://github.com/hestiacp/hestiacp/blob/7f61ab55ac505503bb0ef685b8a920ad83094694/bin/v-generate-password-hash#L30) |
| `crypt` | [bin/v-generate-password-hash:33](https://github.com/hestiacp/hestiacp/blob/7f61ab55ac505503bb0ef685b8a920ad83094694/bin/v-generate-password-hash#L33) |
| `crypt` | [bin/v-generate-password-hash:35](https://github.com/hestiacp/hestiacp/blob/7f61ab55ac505503bb0ef685b8a920ad83094694/bin/v-generate-password-hash#L35) |
| `crypt` | [bin/v-generate-password-hash:39](https://github.com/hestiacp/hestiacp/blob/7f61ab55ac505503bb0ef685b8a920ad83094694/bin/v-generate-password-hash#L39) |
| `crypt` | [bin/v-generate-password-hash:41](https://github.com/hestiacp/hestiacp/blob/7f61ab55ac505503bb0ef685b8a920ad83094694/bin/v-generate-password-hash#L41) |
| `crypt` | [web/api/index.php:135](https://github.com/hestiacp/hestiacp/blob/7f61ab55ac505503bb0ef685b8a920ad83094694/web/api/index.php#L135) |
| `crypt` | [web/api/index.php:139](https://github.com/hestiacp/hestiacp/blob/7f61ab55ac505503bb0ef685b8a920ad83094694/web/api/index.php#L139) |
| `crypt` | [web/api/index.php:141](https://github.com/hestiacp/hestiacp/blob/7f61ab55ac505503bb0ef685b8a920ad83094694/web/api/index.php#L141) |
| `crypt` | [web/api/index.php:167](https://github.com/hestiacp/hestiacp/blob/7f61ab55ac505503bb0ef685b8a920ad83094694/web/api/index.php#L167) |
| `crypt` | [web/login/index.php:153](https://github.com/hestiacp/hestiacp/blob/7f61ab55ac505503bb0ef685b8a920ad83094694/web/login/index.php#L153) |
| `crypt` | [web/login/index.php:157](https://github.com/hestiacp/hestiacp/blob/7f61ab55ac505503bb0ef685b8a920ad83094694/web/login/index.php#L157) |
| `crypt` | [web/login/index.php:159](https://github.com/hestiacp/hestiacp/blob/7f61ab55ac505503bb0ef685b8a920ad83094694/web/login/index.php#L159) |
| `crypt` | [web/login/index.php:184](https://github.com/hestiacp/hestiacp/blob/7f61ab55ac505503bb0ef685b8a920ad83094694/web/login/index.php#L184) |

## Settings of TLS and other protocols

| Protocol | Set in | Where |
|---|---|---|
| BIND DNSSEC validation | settings file | [install/deb/bind/named.conf.options:17](https://github.com/hestiacp/hestiacp/blob/7f61ab55ac505503bb0ef685b8a920ad83094694/install/deb/bind/named.conf.options#L17) |
| PostgreSQL client authentication | settings file | [install/deb/postgresql/pg_hba.conf:5](https://github.com/hestiacp/hestiacp/blob/7f61ab55ac505503bb0ef685b8a920ad83094694/install/deb/postgresql/pg_hba.conf#L5) |
| TLS | vsftpd | [install/deb/vsftpd/vsftpd.conf:36](https://github.com/hestiacp/hestiacp/blob/7f61ab55ac505503bb0ef685b8a920ad83094694/install/deb/vsftpd/vsftpd.conf#L36) |
| TLS 1.2 and 1.3 | Dovecot | [install/common/dovecot/2.3/conf.d/10-ssl.conf:2](https://github.com/hestiacp/hestiacp/blob/7f61ab55ac505503bb0ef685b8a920ad83094694/install/common/dovecot/2.3/conf.d/10-ssl.conf#L2) |
| TLS 1.2 and 1.3 | Dovecot | [install/common/dovecot/2.4/conf.d/10-ssl.conf:6](https://github.com/hestiacp/hestiacp/blob/7f61ab55ac505503bb0ef685b8a920ad83094694/install/common/dovecot/2.4/conf.d/10-ssl.conf#L6) |
| TLS 1.2 and 1.3 | Exim | [install/deb/exim/exim4.conf.4.94.template:69](https://github.com/hestiacp/hestiacp/blob/7f61ab55ac505503bb0ef685b8a920ad83094694/install/deb/exim/exim4.conf.4.94.template#L69) |
| TLS 1.2 and 1.3 | Exim | [install/deb/exim/exim4.conf.4.95.template:71](https://github.com/hestiacp/hestiacp/blob/7f61ab55ac505503bb0ef685b8a920ad83094694/install/deb/exim/exim4.conf.4.95.template#L71) |
| TLS 1.2 and 1.3 | Exim | [install/deb/exim/exim4.conf.template:69](https://github.com/hestiacp/hestiacp/blob/7f61ab55ac505503bb0ef685b8a920ad83094694/install/deb/exim/exim4.conf.template#L69) |
| TLS 1.2 and 1.3 | ProFTPD | [install/deb/proftpd/tls.conf:16](https://github.com/hestiacp/hestiacp/blob/7f61ab55ac505503bb0ef685b8a920ad83094694/install/deb/proftpd/tls.conf#L16) |
| TLS 1.2 and 1.3 | nginx | [install/deb/nginx/nginx.conf:85](https://github.com/hestiacp/hestiacp/blob/7f61ab55ac505503bb0ef685b8a920ad83094694/install/deb/nginx/nginx.conf#L85) |
| TLS 1.2 and 1.3 | nginx | [src/deb/nginx/nginx.conf:76](https://github.com/hestiacp/hestiacp/blob/7f61ab55ac505503bb0ef685b8a920ad83094694/src/deb/nginx/nginx.conf#L76) |

## Libraries of cryptography

| Library | Version | Where |
|---|---|---|
| phpseclib | 2.0.55 | [install/deb/filemanager/filegator/composer.lock:751](https://github.com/hestiacp/hestiacp/blob/7f61ab55ac505503bb0ef685b8a920ad83094694/install/deb/filemanager/filegator/composer.lock#L751) |
| symfony/password-hasher | v6.4.32 | [install/deb/filemanager/filegator/composer.lock:1375](https://github.com/hestiacp/hestiacp/blob/7f61ab55ac505503bb0ef685b8a920ad83094694/install/deb/filemanager/filegator/composer.lock#L1375) |

See [about these files](../../../README.md#about-these-files).
