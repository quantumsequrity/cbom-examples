# Mail-Archiver 2612.1

The cryptography in the container image of [Mail-Archiver](https://github.com/s1t5/mail-archiver) 2612.1, listed with [qnsqy-cbom](https://github.com/quantumsequrity/qnsqy-cbom) 1.2.0 on 30 December 2026. It is the one for Linux on x86-64 with this digest:

| Image | Made on | Digest | CycloneDX file |
|---|---|---|---|
| `docker.io/s1t5/mailarchiver:2612.1` | 18 December 2026 | `sha256:30dbbc816c3f968a803f0d20022bff04c02f974da5825128b00a1ef9953ab6e8` | [mail-archiver.cbom.json](mail-archiver.cbom.json) |

The tables below have one row for each file with cryptography. The number says how many algorithms a file holds, each size and mode counted, and not how many of them Mail-Archiver uses. Where no library is named, the tool found algorithms in the file but not whose they are: it is a settings file, source code, or a program that does not say which library it holds or calls. A file that a later layer of the image replaces stands only in the CycloneDX file. So do `Unknown (AES-128-GCM-SIV)`, `Unknown (AES-256-GCM-SIV)`, `Unknown (Balloon)`, `Unknown (chosen at run time)`, `Unknown (Composite ML-DSA, its parts not known)`, `Unknown (HMAC-Streebog-256)`, `Unknown (HMAC-Streebog-512)`, `Unknown (Salsa20/12)` and 2 more names, which the number leaves out.

Make it yourself:

```
docker pull docker.io/s1t5/mailarchiver@sha256:30dbbc816c3f968a803f0d20022bff04c02f974da5825128b00a1ef9953ab6e8
docker save docker.io/s1t5/mailarchiver@sha256:30dbbc816c3f968a803f0d20022bff04c02f974da5825128b00a1ef9953ab6e8 -o mail-archiver.tar
npx qnsqy-cbom scan mail-archiver.tar --target-name Mail-Archiver --target-version 2612.1 --output mail-archiver.cbom.json
```

## Libraries and programs

| File | Library | Version | Algorithms |
|---|---|---|---|
| `usr/lib/x86_64-linux-gnu/libcrypto.so.3` | OpenSSL | 3.0.13 | 189 |
| `usr/lib/x86_64-linux-gnu/libnettle.so.8.8` | nettle |  | 100 |
| `usr/lib/x86_64-linux-gnu/libgnutls.so.30.37.1` | GnuTLS | 3.8.3 | 65 |
| `usr/lib/x86_64-linux-gnu/libhogweed.so.6.8` | nettle |  | 25 |
| `usr/lib/x86_64-linux-gnu/libssh.so.4.9.6` | libssh | 0.10.6 | 17 |
| `usr/lib/x86_64-linux-gnu/libgcrypt.so.20.4.3` | Libgcrypt | 1.10.3 | 13 |
| `usr/lib/x86_64-linux-gnu/libmd.so.0.1.0` | libmd |  | 10 |
| `usr/lib/x86_64-linux-gnu/libssl.so.3` | OpenSSL | 3 | 8 |
| `usr/lib/x86_64-linux-gnu/libk5crypto.so.3.1` | MIT Kerberos |  | 4 |
| `usr/lib/x86_64-linux-gnu/libcrypt.so.1.1.0` | crypt, for passwords |  | 3 |
| `app/MailArchiver.deps.json` | Bouncy Castle for .NET (NuGet package BouncyCastle.Cryptography)<br>Microsoft IdentityModel (NuGet package Microsoft.IdentityModel.JsonWebTokens)<br>Microsoft IdentityModel (NuGet package Microsoft.IdentityModel.Tokens)<br>Microsoft IdentityModel (NuGet package System.IdentityModel.Tokens.Jwt)<br>Microsoft.Bcl.Cryptography (NuGet)<br>System.Security.Cryptography.ProtectedData (NuGet) | 2.6.2<br>8.19.2<br>8.19.2<br>8.19.2<br>10.0.2<br>4.5.0 |  |
| `var/lib/dpkg/status` | GnuPG (dpkg package gnupg2)<br>GnuTLS (dpkg package gnutls28)<br>Libgcrypt (dpkg package libgcrypt20)<br>MIT Kerberos (dpkg package krb5)<br>OpenSSL (dpkg package)<br>libmd (dpkg package)<br>libssh (dpkg package)<br>libxcrypt (dpkg package)<br>nettle (dpkg package)<br>p11-kit (dpkg package) | 2.4.4-2ubuntu17.7<br>3.8.3-1.1ubuntu3.6<br>1.10.3-2ubuntu0.2<br>1.20.1-6ubuntu2.12<br>3.0.13-0ubuntu3.18<br>1.1.0-2build1.1<br>0.10.6-2ubuntu0.6<br>1:4.4.36-4build1<br>3.9.1-2.2build1.1<br>0.25.3-4ubuntu2.2 |  |
| `usr/lib/x86_64-linux-gnu/ossl-modules/legacy.so` | linked with OpenSSL |  | 28 |
| `app/Microsoft.IdentityModel.Tokens.dll` |  |  | 12 |
| `usr/bin/openssl` | linked with OpenSSL |  | 12 |
| `usr/share/dotnet/shared/Microsoft.AspNetCore.App/10.0.16/System.Security.Cryptography.Pkcs.dll` |  |  | 12 |
| `usr/share/dotnet/shared/Microsoft.AspNetCore.App/10.0.16/System.Security.Cryptography.Xml.dll` |  |  | 12 |
| `app/Npgsql.dll` |  |  | 9 |
| `app/MailKit.dll` |  |  | 8 |
| `app/MimeKit.dll` |  |  | 8 |
| `usr/share/dotnet/shared/Microsoft.NETCore.App/10.0.16/System.Net.Security.dll` |  |  | 8 |
| `usr/share/dotnet/shared/Microsoft.AspNetCore.App/10.0.16/Microsoft.AspNetCore.DataProtection.dll` |  |  | 7 |
| `usr/bin/cksum` | linked with OpenSSL |  | 6 |
| `etc/ssl/openssl.cnf` |  |  | 5 |
| `usr/lib/x86_64-linux-gnu/libcurl.so.4.8.0` | linked with OpenSSL, libssh |  | 5 |
| `usr/share/dotnet/shared/Microsoft.AspNetCore.App/10.0.16/Microsoft.AspNetCore.Server.Kestrel.Core.dll` |  |  | 5 |
| `app/MailArchiver.dll` |  |  | 4 |
| `usr/share/dotnet/shared/Microsoft.AspNetCore.App/10.0.16/Microsoft.AspNetCore.Cryptography.KeyDerivation.dll` |  |  | 4 |
| `app/BouncyCastle.Cryptography.dll` |  |  | 3 |
| `app/Microsoft.Bcl.Cryptography.dll` |  |  | 3 |
| `app/Microsoft.Graph.Core.dll` |  |  | 3 |
| `app/Otp.NET.dll` |  |  | 3 |
| `usr/lib/x86_64-linux-gnu/krb5/plugins/preauth/spake.so` | linked with MIT Kerberos, OpenSSL |  | 3 |
| `usr/lib/x86_64-linux-gnu/librtmp.so.1` | linked with GnuTLS, nettle |  | 3 |
| `usr/share/dotnet/shared/Microsoft.AspNetCore.App/10.0.16/Microsoft.AspNetCore.Identity.dll` |  |  | 3 |
| `app/Azure.Core.dll` |  |  | 2 |
| `app/Microsoft.Identity.Client.dll` |  |  | 2 |

And 47 more files with at most 2 algorithms each.

## Certificates and public keys

| File | Certificates | Other public keys |
|---|---|---|
| `etc/ssl/certs/ca-certificates.crt` | 112 |  |
| `usr/share/ca-certificates/mozilla/` (112 files) | 112 |  |
| `usr/share/keyrings/` (4 files) |  | 8 |
| `etc/apt/trusted.gpg.d/ubuntu-keyring-2012-cdimage.gpg` |  | 1 |
| `etc/apt/trusted.gpg.d/ubuntu-keyring-2018-archive.gpg` |  | 1 |

See [about these files](../../../README.md#about-these-files).
