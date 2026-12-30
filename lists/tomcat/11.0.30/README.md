# Apache Tomcat 11.0.30

The cryptography in the source of [Apache Tomcat](https://github.com/apache/tomcat) 11.0.30, listed with [qnsqy-cbom](https://github.com/quantumsequrity/qnsqy-cbom) 1.2.0 on 30 December 2026.

**[tomcat.cbom.json](tomcat.cbom.json)** is the list as a CycloneDX 1.7 file. The tables below leave out tests, documentation and the keys of the makers (`KEYS`). The file has these places too, and also 2 certificates and 2 public keys, which the tables do not show.

Make it yourself:

```
git clone --depth 1 --branch 11.0.30 https://github.com/apache/tomcat
npx qnsqy-cbom scan tomcat --target-name "Apache Tomcat" --target-version 11.0.30 --output tomcat.cbom.json
```

## Algorithms

| Algorithm | Where |
|---|---|
| JKS-KeyProtector-SHA-1 | [java/org/apache/catalina/tribes/membership/cloud/AbstractStreamProvider.java:166](https://github.com/apache/tomcat/blob/c12a83c2ca7509fb747646d1f8ee43753d5bb10a/java/org/apache/catalina/tribes/membership/cloud/AbstractStreamProvider.java#L166)<br>[java/org/apache/catalina/tribes/membership/cloud/CertificateStreamProvider.java:71](https://github.com/apache/tomcat/blob/c12a83c2ca7509fb747646d1f8ee43753d5bb10a/java/org/apache/catalina/tribes/membership/cloud/CertificateStreamProvider.java#L71)<br>[java/org/apache/tomcat/util/net/SSLUtilBase.java:393](https://github.com/apache/tomcat/blob/c12a83c2ca7509fb747646d1f8ee43753d5bb10a/java/org/apache/tomcat/util/net/SSLUtilBase.java#L393) |
| MD5 | [java/org/apache/catalina/tribes/membership/cloud/CloudMembershipProvider.java:118](https://github.com/apache/tomcat/blob/c12a83c2ca7509fb747646d1f8ee43753d5bb10a/java/org/apache/catalina/tribes/membership/cloud/CloudMembershipProvider.java#L118)<br>[java/org/apache/tomcat/util/net/jsse/PEMFile.java:657](https://github.com/apache/tomcat/blob/c12a83c2ca7509fb747646d1f8ee43753d5bb10a/java/org/apache/tomcat/util/net/jsse/PEMFile.java#L657) |
| RSA-3072 | [res/install-win/Uninstall.exe.sig](https://github.com/apache/tomcat/blob/c12a83c2ca7509fb747646d1f8ee43753d5bb10a/res/install-win/Uninstall.exe.sig)<br>[res/install-win/tomcat-installer.exe.sig](https://github.com/apache/tomcat/blob/c12a83c2ca7509fb747646d1f8ee43753d5bb10a/res/install-win/tomcat-installer.exe.sig) |
| RSA-4096 | [res/install-win/Uninstall.exe.sig](https://github.com/apache/tomcat/blob/c12a83c2ca7509fb747646d1f8ee43753d5bb10a/res/install-win/Uninstall.exe.sig)<br>[res/install-win/tomcat-installer.exe.sig](https://github.com/apache/tomcat/blob/c12a83c2ca7509fb747646d1f8ee43753d5bb10a/res/install-win/tomcat-installer.exe.sig) |
| RSA-PKCS1-1.5-SHA-256 | [res/install-win/Uninstall.exe.sig](https://github.com/apache/tomcat/blob/c12a83c2ca7509fb747646d1f8ee43753d5bb10a/res/install-win/Uninstall.exe.sig)<br>[res/install-win/tomcat-installer.exe.sig](https://github.com/apache/tomcat/blob/c12a83c2ca7509fb747646d1f8ee43753d5bb10a/res/install-win/tomcat-installer.exe.sig) |
| SHA-1 | [java/org/apache/tomcat/util/net/AbstractEndpoint.java:690](https://github.com/apache/tomcat/blob/c12a83c2ca7509fb747646d1f8ee43753d5bb10a/java/org/apache/tomcat/util/net/AbstractEndpoint.java#L690) |
| SHA-256 | [java/org/apache/catalina/webresources/AbstractResource.java:148](https://github.com/apache/tomcat/blob/c12a83c2ca7509fb747646d1f8ee43753d5bb10a/java/org/apache/catalina/webresources/AbstractResource.java#L148)<br>[java/org/apache/tomcat/util/net/AbstractEndpoint.java:685](https://github.com/apache/tomcat/blob/c12a83c2ca7509fb747646d1f8ee43753d5bb10a/java/org/apache/tomcat/util/net/AbstractEndpoint.java#L685) |
| SHA1PRNG | [java/org/apache/tomcat/websocket/Util.java:142](https://github.com/apache/tomcat/blob/c12a83c2ca7509fb747646d1f8ee43753d5bb10a/java/org/apache/tomcat/websocket/Util.java#L142) |

## Chosen at run time

The list has the place of each of these calls. Most often the algorithm comes from a variable, a setting or a key. In the file they stand under "Unknown (chosen at run time)".

| Call | Where |
|---|---|
| `SecretKeyFactory.getInstance` | [java/org/apache/catalina/realm/SecretKeyCredentialHandler.java:73](https://github.com/apache/tomcat/blob/c12a83c2ca7509fb747646d1f8ee43753d5bb10a/java/org/apache/catalina/realm/SecretKeyCredentialHandler.java#L73) |
| `Cipher.getInstance` | [java/org/apache/catalina/tribes/group/interceptors/EncryptInterceptor.java:621](https://github.com/apache/tomcat/blob/c12a83c2ca7509fb747646d1f8ee43753d5bb10a/java/org/apache/catalina/tribes/group/interceptors/EncryptInterceptor.java#L621) |
| `Cipher.getInstance` | [java/org/apache/catalina/tribes/group/interceptors/EncryptInterceptor.java:623](https://github.com/apache/tomcat/blob/c12a83c2ca7509fb747646d1f8ee43753d5bb10a/java/org/apache/catalina/tribes/group/interceptors/EncryptInterceptor.java#L623) |
| `Cipher.getInstance` | [java/org/apache/tomcat/util/net/jsse/PEMFile.java:471](https://github.com/apache/tomcat/blob/c12a83c2ca7509fb747646d1f8ee43753d5bb10a/java/org/apache/tomcat/util/net/jsse/PEMFile.java#L471) |
| `Cipher.getInstance` | [java/org/apache/tomcat/util/net/jsse/PEMFile.java:591](https://github.com/apache/tomcat/blob/c12a83c2ca7509fb747646d1f8ee43753d5bb10a/java/org/apache/tomcat/util/net/jsse/PEMFile.java#L591) |
| `KeyFactory.getInstance` | [java/org/apache/tomcat/util/net/jsse/PEMFile.java:630](https://github.com/apache/tomcat/blob/c12a83c2ca7509fb747646d1f8ee43753d5bb10a/java/org/apache/tomcat/util/net/jsse/PEMFile.java#L630) |
| `KeyFactory.getInstance` | [java/org/apache/tomcat/util/net/jsse/PEMFile.java:638](https://github.com/apache/tomcat/blob/c12a83c2ca7509fb747646d1f8ee43753d5bb10a/java/org/apache/tomcat/util/net/jsse/PEMFile.java#L638) |
| `SecretKeyFactory.getInstance` | [java/org/apache/tomcat/util/net/jsse/PEMFile.java:679](https://github.com/apache/tomcat/blob/c12a83c2ca7509fb747646d1f8ee43753d5bb10a/java/org/apache/tomcat/util/net/jsse/PEMFile.java#L679) |
| `MessageDigest.getInstance` | [java/org/apache/tomcat/util/security/ConcurrentMessageDigest.java:141](https://github.com/apache/tomcat/blob/c12a83c2ca7509fb747646d1f8ee43753d5bb10a/java/org/apache/tomcat/util/security/ConcurrentMessageDigest.java#L141) |
| `MessageDigest.getInstance` | [java/org/apache/tomcat/util/security/ConcurrentMessageDigest.java:179](https://github.com/apache/tomcat/blob/c12a83c2ca7509fb747646d1f8ee43753d5bb10a/java/org/apache/tomcat/util/security/ConcurrentMessageDigest.java#L179) |
| `MessageDigest.getInstance` | [java/org/apache/tomcat/websocket/DigestAuthenticator.java:188](https://github.com/apache/tomcat/blob/c12a83c2ca7509fb747646d1f8ee43753d5bb10a/java/org/apache/tomcat/websocket/DigestAuthenticator.java#L188) |

## TLS settings

| Protocol | Set in | Where |
|---|---|---|
| TLS | Java program | [java/org/apache/catalina/realm/JNDIRealm.java:2825](https://github.com/apache/tomcat/blob/c12a83c2ca7509fb747646d1f8ee43753d5bb10a/java/org/apache/catalina/realm/JNDIRealm.java#L2825) |
| TLS | Java program | [java/org/apache/tomcat/util/net/AbstractEndpoint.java:579](https://github.com/apache/tomcat/blob/c12a83c2ca7509fb747646d1f8ee43753d5bb10a/java/org/apache/tomcat/util/net/AbstractEndpoint.java#L579) |
| TLS | Java program | [java/org/apache/tomcat/util/net/AbstractEndpoint.java:733](https://github.com/apache/tomcat/blob/c12a83c2ca7509fb747646d1f8ee43753d5bb10a/java/org/apache/tomcat/util/net/AbstractEndpoint.java#L733) |
| TLS | Java program | [java/org/apache/tomcat/util/net/SSLHostConfig.java:453](https://github.com/apache/tomcat/blob/c12a83c2ca7509fb747646d1f8ee43753d5bb10a/java/org/apache/tomcat/util/net/SSLHostConfig.java#L453) |
| TLS | Java program | [java/org/apache/tomcat/util/net/jsse/JSSESSLContext.java:48](https://github.com/apache/tomcat/blob/c12a83c2ca7509fb747646d1f8ee43753d5bb10a/java/org/apache/tomcat/util/net/jsse/JSSESSLContext.java#L48) |

See [about these files](../../../README.md#about-these-files).
