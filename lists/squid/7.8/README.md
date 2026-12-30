# Squid 7.8

The cryptography in the source of [Squid](https://github.com/squid-cache/squid) 7.8, listed with [qnsqy-cbom](https://github.com/quantumsequrity/qnsqy-cbom) 1.2.0 on 30 December 2026.

**[squid.cbom.json](squid.cbom.json)** is the list as a CycloneDX 1.7 file. The tables below name everything in it.

Make it yourself:

```
git clone --depth 1 --branch SQUID_7_8 https://github.com/squid-cache/squid
npx qnsqy-cbom scan squid --target-name Squid --target-version 7.8 --output squid.cbom.json
```

## Algorithms

| Algorithm | Where |
|---|---|
| MD5 | [mksnapshot-cron.sh:59](https://github.com/squid-cache/squid/blob/16716ff240b3d1fc07dd8cf019528d2c057a1683/mksnapshot-cron.sh#L59) |
| RSA | [src/ssl/gadgets.cc:102](https://github.com/squid-cache/squid/blob/16716ff240b3d1fc07dd8cf019528d2c057a1683/src/ssl/gadgets.cc#L102) |
| RSA-1024 | [src/ssl/support.cc:200](https://github.com/squid-cache/squid/blob/16716ff240b3d1fc07dd8cf019528d2c057a1683/src/ssl/support.cc#L200) |
| RSA-2048 | [src/ssl/gadgets.cc:110](https://github.com/squid-cache/squid/blob/16716ff240b3d1fc07dd8cf019528d2c057a1683/src/ssl/gadgets.cc#L110) |
| RSA-512 | [src/ssl/support.cc:185](https://github.com/squid-cache/squid/blob/16716ff240b3d1fc07dd8cf019528d2c057a1683/src/ssl/support.cc#L185) |
| SHA-1 | [src/ssl/gadgets.cc:772](https://github.com/squid-cache/squid/blob/16716ff240b3d1fc07dd8cf019528d2c057a1683/src/ssl/gadgets.cc#L772)<br>[src/ssl/gadgets.cc:783](https://github.com/squid-cache/squid/blob/16716ff240b3d1fc07dd8cf019528d2c057a1683/src/ssl/gadgets.cc#L783)<br>[src/ssl/support.cc:900](https://github.com/squid-cache/squid/blob/16716ff240b3d1fc07dd8cf019528d2c057a1683/src/ssl/support.cc#L900) |

## Chosen at run time

The list has the place of each of these calls. Most often the algorithm comes from a variable, a setting or a key. In the file they stand under "Unknown (chosen at run time)".

| Call | Where |
|---|---|
| `crypt` | [src/auth/basic/getpwnam/basic_getpwnam_auth.cc:62](https://github.com/squid-cache/squid/blob/16716ff240b3d1fc07dd8cf019528d2c057a1683/src/auth/basic/getpwnam/basic_getpwnam_auth.cc#L62) |
| `crypt` | [src/auth/basic/getpwnam/basic_getpwnam_auth.cc:80](https://github.com/squid-cache/squid/blob/16716ff240b3d1fc07dd8cf019528d2c057a1683/src/auth/basic/getpwnam/basic_getpwnam_auth.cc#L80) |
| `crypt` | [src/auth/basic/NCSA/basic_ncsa_auth.cc:129](https://github.com/squid-cache/squid/blob/16716ff240b3d1fc07dd8cf019528d2c057a1683/src/auth/basic/NCSA/basic_ncsa_auth.cc#L129) |
| `crypt` | [src/auth/basic/NCSA/basic_ncsa_auth.cc:134](https://github.com/squid-cache/squid/blob/16716ff240b3d1fc07dd8cf019528d2c057a1683/src/auth/basic/NCSA/basic_ncsa_auth.cc#L134) |
| `crypt` | [src/auth/basic/NCSA/basic_ncsa_auth.cc:138](https://github.com/squid-cache/squid/blob/16716ff240b3d1fc07dd8cf019528d2c057a1683/src/auth/basic/NCSA/basic_ncsa_auth.cc#L138) |
| `crypt` | [src/auth/basic/NIS/basic_nis_auth.cc:81](https://github.com/squid-cache/squid/blob/16716ff240b3d1fc07dd8cf019528d2c057a1683/src/auth/basic/NIS/basic_nis_auth.cc#L81) |
| `EVP_get_digestbyname` | [src/ssl/crtd_message.cc:216](https://github.com/squid-cache/squid/blob/16716ff240b3d1fc07dd8cf019528d2c057a1683/src/ssl/crtd_message.cc#L216) |
| `X509_sign` | [src/ssl/gadgets.cc:61](https://github.com/squid-cache/squid/blob/16716ff240b3d1fc07dd8cf019528d2c057a1683/src/ssl/gadgets.cc#L61) |
| `EVP_get_digestbyname` | [src/ssl/gadgets.cc:722](https://github.com/squid-cache/squid/blob/16716ff240b3d1fc07dd8cf019528d2c057a1683/src/ssl/gadgets.cc#L722) |
| `EVP_get_digestbyname` | [src/ssl/support.cc:772](https://github.com/squid-cache/squid/blob/16716ff240b3d1fc07dd8cf019528d2c057a1683/src/ssl/support.cc#L772) |

## TLS settings

| Protocol | Set in | Where |
|---|---|---|
| TLS | C++ program | [src/security/PeerOptions.cc:534](https://github.com/squid-cache/squid/blob/16716ff240b3d1fc07dd8cf019528d2c057a1683/src/security/PeerOptions.cc#L534) |
| TLS | C++ program | [src/security/ServerOptions.cc:474](https://github.com/squid-cache/squid/blob/16716ff240b3d1fc07dd8cf019528d2c057a1683/src/security/ServerOptions.cc#L474) |
| TLS | C++ program | [src/ssl/bio.cc:600](https://github.com/squid-cache/squid/blob/16716ff240b3d1fc07dd8cf019528d2c057a1683/src/ssl/bio.cc#L600) |
| TLS | C++ program | [src/ssl/support.cc:806](https://github.com/squid-cache/squid/blob/16716ff240b3d1fc07dd8cf019528d2c057a1683/src/ssl/support.cc#L806) |

See [about these files](../../../README.md#about-these-files).
