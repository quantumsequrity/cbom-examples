# TinyPilot 2.5.0

The cryptography in the source of [TinyPilot](https://github.com/tiny-pilot/tinypilot) 2.5.0, listed with [qnsqy-cbom](https://github.com/quantumsequrity/qnsqy-cbom) 1.2.0 on 30 December 2026.

**[tinypilot.cbom.json](tinypilot.cbom.json)** is the list as a CycloneDX 1.7 file. The tables below name everything in it.

Make it yourself:

```
git clone --depth 1 --branch 2.5.0 https://github.com/tiny-pilot/tinypilot
npx qnsqy-cbom scan tinypilot --target-name TinyPilot --target-version 2.5.0 --output tinypilot.cbom.json
```

## Algorithms

| Algorithm | Where |
|---|---|
| AES-256-CBC | [debian-pkg/usr/share/tinypilot/templates/tinypilot.conf.j2:44](https://github.com/tiny-pilot/tinypilot/blob/75d8d96e6a6a6fe0cf660290b1caa48ce1d9fbee/debian-pkg/usr/share/tinypilot/templates/tinypilot.conf.j2#L44) |
| AES-256-GCM | [debian-pkg/usr/share/tinypilot/templates/tinypilot.conf.j2:44](https://github.com/tiny-pilot/tinypilot/blob/75d8d96e6a6a6fe0cf660290b1caa48ce1d9fbee/debian-pkg/usr/share/tinypilot/templates/tinypilot.conf.j2#L44) |
| ECDHE | [debian-pkg/usr/share/tinypilot/templates/tinypilot.conf.j2:44](https://github.com/tiny-pilot/tinypilot/blob/75d8d96e6a6a6fe0cf660290b1caa48ce1d9fbee/debian-pkg/usr/share/tinypilot/templates/tinypilot.conf.j2#L44) |
| ECDHE-P-384 | [debian-pkg/usr/share/tinypilot/templates/tinypilot.conf.j2:45](https://github.com/tiny-pilot/tinypilot/blob/75d8d96e6a6a6fe0cf660290b1caa48ce1d9fbee/debian-pkg/usr/share/tinypilot/templates/tinypilot.conf.j2#L45) |
| ECDSA | [debian-pkg/usr/share/tinypilot/templates/tinypilot.conf.j2:44](https://github.com/tiny-pilot/tinypilot/blob/75d8d96e6a6a6fe0cf660290b1caa48ce1d9fbee/debian-pkg/usr/share/tinypilot/templates/tinypilot.conf.j2#L44) |
| FFDHE | [debian-pkg/usr/share/tinypilot/templates/tinypilot.conf.j2:44](https://github.com/tiny-pilot/tinypilot/blob/75d8d96e6a6a6fe0cf660290b1caa48ce1d9fbee/debian-pkg/usr/share/tinypilot/templates/tinypilot.conf.j2#L44) |
| HMAC-SHA-384 | [debian-pkg/usr/share/tinypilot/templates/tinypilot.conf.j2:44](https://github.com/tiny-pilot/tinypilot/blob/75d8d96e6a6a6fe0cf660290b1caa48ce1d9fbee/debian-pkg/usr/share/tinypilot/templates/tinypilot.conf.j2#L44) |
| PBKDF2-SHA-256 | [app/password.py:5](https://github.com/tiny-pilot/tinypilot/blob/75d8d96e6a6a6fe0cf660290b1caa48ce1d9fbee/app/password.py#L5) |
| RSA-4096 | [debian-pkg/opt/tinypilot-privileged/scripts/cycle-nginx-tls-keys:42](https://github.com/tiny-pilot/tinypilot/blob/75d8d96e6a6a6fe0cf660290b1caa48ce1d9fbee/debian-pkg/opt/tinypilot-privileged/scripts/cycle-nginx-tls-keys#L42)<br>[debian-pkg/opt/tinypilot-privileged/scripts/generate-nginx-ca-keypair:51](https://github.com/tiny-pilot/tinypilot/blob/75d8d96e6a6a6fe0cf660290b1caa48ce1d9fbee/debian-pkg/opt/tinypilot-privileged/scripts/generate-nginx-ca-keypair#L51) |
| RSA-PKCS1-1.5 | [debian-pkg/usr/share/tinypilot/templates/tinypilot.conf.j2:44](https://github.com/tiny-pilot/tinypilot/blob/75d8d96e6a6a6fe0cf660290b1caa48ce1d9fbee/debian-pkg/usr/share/tinypilot/templates/tinypilot.conf.j2#L44) |

## TLS settings

| Protocol | Set in | Where |
|---|---|---|
| TLS 1.2 | nginx | [debian-pkg/usr/share/tinypilot/templates/tinypilot.conf.j2:42](https://github.com/tiny-pilot/tinypilot/blob/75d8d96e6a6a6fe0cf660290b1caa48ce1d9fbee/debian-pkg/usr/share/tinypilot/templates/tinypilot.conf.j2#L42) |

## Libraries of cryptography

| Library | Version | Where |
|---|---|---|
| ItsDangerous | 2.2.0 | [requirements.txt:19](https://github.com/tiny-pilot/tinypilot/blob/75d8d96e6a6a6fe0cf660290b1caa48ce1d9fbee/requirements.txt#L19) |
| passlib | 1.7.4 | [requirements.txt:9](https://github.com/tiny-pilot/tinypilot/blob/75d8d96e6a6a6fe0cf660290b1caa48ce1d9fbee/requirements.txt#L9) |

See [about these files](../../../README.md#about-these-files).
