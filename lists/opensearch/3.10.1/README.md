# OpenSearch 3.10.1

The cryptography in the source of [OpenSearch](https://github.com/opensearch-project/OpenSearch) 3.10.1, listed with [qnsqy-cbom](https://github.com/quantumsequrity/qnsqy-cbom) 1.2.0 on 30 December 2026.

**[opensearch.cbom.json](opensearch.cbom.json)** is the list as a CycloneDX 1.7 file. The tables below leave out tests. The file has these places too, and also 2 public keys, `Unknown (PBE)`, `Unknown (PEM block DSA PARAMETERS not read)` and `Unknown (PEM block EC PARAMETERS not read)`, which the tables do not show.

Make it yourself:

```
git clone --depth 1 --branch 3.10.1 https://github.com/opensearch-project/OpenSearch
npx qnsqy-cbom scan OpenSearch --target-name OpenSearch --target-version 3.10.1 --output opensearch.cbom.json
```

## Algorithms

| Algorithm | Where |
|---|---|
| AES | [server/src/main/java/org/opensearch/common/settings/KeyStoreWrapper.java:351](https://github.com/opensearch-project/OpenSearch/blob/8f41a7a09efd4fc25dfb52f8fa392a1bb930c260/server/src/main/java/org/opensearch/common/settings/KeyStoreWrapper.java#L351) |
| HMAC-SHA-256 | [libs/netty4/src/main/java/org/opensearch/http/netty4/http3/SecureQuicTokenHandler.java:73](https://github.com/opensearch-project/OpenSearch/blob/8f41a7a09efd4fc25dfb52f8fa392a1bb930c260/libs/netty4/src/main/java/org/opensearch/http/netty4/http3/SecureQuicTokenHandler.java#L73)<br>[libs/netty4/src/main/java/org/opensearch/http/netty4/http3/SecureQuicTokenHandler.java:74](https://github.com/opensearch-project/OpenSearch/blob/8f41a7a09efd4fc25dfb52f8fa392a1bb930c260/libs/netty4/src/main/java/org/opensearch/http/netty4/http3/SecureQuicTokenHandler.java#L74)<br>[libs/netty4/src/main/java/org/opensearch/http/netty4/http3/SecureQuicTokenHandler.java:108](https://github.com/opensearch-project/OpenSearch/blob/8f41a7a09efd4fc25dfb52f8fa392a1bb930c260/libs/netty4/src/main/java/org/opensearch/http/netty4/http3/SecureQuicTokenHandler.java#L108)<br>and 1 more |
| MD5 | `gradle/wrapper/gradle-wrapper.jar!/org/gradle/wrapper/Install.class` |
| PBKDF2-SHA-512 | [server/src/main/java/org/opensearch/common/settings/ConsistentSettingsService.java:85](https://github.com/opensearch-project/OpenSearch/blob/8f41a7a09efd4fc25dfb52f8fa392a1bb930c260/server/src/main/java/org/opensearch/common/settings/ConsistentSettingsService.java#L85)<br>[server/src/main/java/org/opensearch/common/settings/ConsistentSettingsService.java:238](https://github.com/opensearch-project/OpenSearch/blob/8f41a7a09efd4fc25dfb52f8fa392a1bb930c260/server/src/main/java/org/opensearch/common/settings/ConsistentSettingsService.java#L238)<br>[server/src/main/java/org/opensearch/common/settings/KeyStoreWrapper.java:348](https://github.com/opensearch-project/OpenSearch/blob/8f41a7a09efd4fc25dfb52f8fa392a1bb930c260/server/src/main/java/org/opensearch/common/settings/KeyStoreWrapper.java#L348)<br>and 1 more |
| RSA-2048 | [plugins/repository-gcs/build.gradle:337](https://github.com/opensearch-project/OpenSearch/blob/8f41a7a09efd4fc25dfb52f8fa392a1bb930c260/plugins/repository-gcs/build.gradle#L337) |
| RSA-PKCS1-1.5-4096 | [distribution/tools/plugin-cli/src/main/resources/public_key.sig:1](https://github.com/opensearch-project/OpenSearch/blob/8f41a7a09efd4fc25dfb52f8fa392a1bb930c260/distribution/tools/plugin-cli/src/main/resources/public_key.sig#L1) |
| SHA-1 | [buildSrc/src/main/java/org/opensearch/gradle/precommit/DependencyLicensesTask.java:404](https://github.com/opensearch-project/OpenSearch/blob/8f41a7a09efd4fc25dfb52f8fa392a1bb930c260/buildSrc/src/main/java/org/opensearch/gradle/precommit/DependencyLicensesTask.java#L404)<br>[sandbox/plugins/analytics-backend-datafusion/rust/src/udf/sha1.rs:113](https://github.com/opensearch-project/OpenSearch/blob/8f41a7a09efd4fc25dfb52f8fa392a1bb930c260/sandbox/plugins/analytics-backend-datafusion/rust/src/udf/sha1.rs#L113) |
| SHA-256 | [sandbox/libs/dataformat-native/build.gradle:82](https://github.com/opensearch-project/OpenSearch/blob/8f41a7a09efd4fc25dfb52f8fa392a1bb930c260/sandbox/libs/dataformat-native/build.gradle#L82)<br>`gradle/wrapper/gradle-wrapper.jar!/org/gradle/wrapper/Install.class` |

## Chosen at run time

The list has the place of each of these calls. Most often the algorithm comes from a variable, a setting or a key. In the file they stand under "Unknown (chosen at run time)".

| Call | Where |
|---|---|
| `MessageDigest.getInstance` | [distribution/tools/plugin-cli/src/main/java/org/opensearch/tools/cli/plugin/InstallPluginCommand.java:582](https://github.com/opensearch-project/OpenSearch/blob/8f41a7a09efd4fc25dfb52f8fa392a1bb930c260/distribution/tools/plugin-cli/src/main/java/org/opensearch/tools/cli/plugin/InstallPluginCommand.java#L582) |
| `MessageDigest.getInstance` | [libs/ssl-config/src/main/java/org/opensearch/common/ssl/SslUtil.java:55](https://github.com/opensearch-project/OpenSearch/blob/8f41a7a09efd4fc25dfb52f8fa392a1bb930c260/libs/ssl-config/src/main/java/org/opensearch/common/ssl/SslUtil.java#L55) |
| `MessageDigest.getInstance` | [server/src/main/java/org/opensearch/common/hash/MessageDigests.java:51](https://github.com/opensearch-project/OpenSearch/blob/8f41a7a09efd4fc25dfb52f8fa392a1bb930c260/server/src/main/java/org/opensearch/common/hash/MessageDigests.java#L51) |
| `Cipher.getInstance` | [server/src/main/java/org/opensearch/common/settings/KeyStoreWrapper.java:354](https://github.com/opensearch-project/OpenSearch/blob/8f41a7a09efd4fc25dfb52f8fa392a1bb930c260/server/src/main/java/org/opensearch/common/settings/KeyStoreWrapper.java#L354) |

## TLS settings

| Protocol | Set in | Where |
|---|---|---|
| TLS | Java program | [libs/ssl-config/src/main/java/org/opensearch/common/ssl/SslConfiguration.java:152](https://github.com/opensearch-project/OpenSearch/blob/8f41a7a09efd4fc25dfb52f8fa392a1bb930c260/libs/ssl-config/src/main/java/org/opensearch/common/ssl/SslConfiguration.java#L152) |
| TLS | Java program | [plugins/arrow-flight-rpc/src/main/java/io/netty/handler/ssl/AlpnAwareSSLEngineWrapper.java:79](https://github.com/opensearch-project/OpenSearch/blob/8f41a7a09efd4fc25dfb52f8fa392a1bb930c260/plugins/arrow-flight-rpc/src/main/java/io/netty/handler/ssl/AlpnAwareSSLEngineWrapper.java#L79) |
| TLS | Java program | [plugins/arrow-flight-rpc/src/main/java/io/netty/handler/ssl/AlpnAwareSSLEngineWrapper.java:94](https://github.com/opensearch-project/OpenSearch/blob/8f41a7a09efd4fc25dfb52f8fa392a1bb930c260/plugins/arrow-flight-rpc/src/main/java/io/netty/handler/ssl/AlpnAwareSSLEngineWrapper.java#L94) |
| TLS 1.1, 1.2 and 1.3 | Java program | [modules/transport-netty4/src/main/java/org/opensearch/transport/netty4/ssl/SslUtils.java:45](https://github.com/opensearch-project/OpenSearch/blob/8f41a7a09efd4fc25dfb52f8fa392a1bb930c260/modules/transport-netty4/src/main/java/org/opensearch/transport/netty4/ssl/SslUtils.java#L45) |
| TLS 1.1, 1.2 and 1.3 | Java program | [modules/transport-netty4/src/main/java/org/opensearch/transport/netty4/ssl/SslUtils.java:56](https://github.com/opensearch-project/OpenSearch/blob/8f41a7a09efd4fc25dfb52f8fa392a1bb930c260/modules/transport-netty4/src/main/java/org/opensearch/transport/netty4/ssl/SslUtils.java#L56) |
| TLS 1.1, 1.2 and 1.3 | Java program | [plugins/transport-reactor-netty4/src/main/java/org/opensearch/http/reactor/netty4/ssl/SslUtils.java:38](https://github.com/opensearch-project/OpenSearch/blob/8f41a7a09efd4fc25dfb52f8fa392a1bb930c260/plugins/transport-reactor-netty4/src/main/java/org/opensearch/http/reactor/netty4/ssl/SslUtils.java#L38) |
| TLS 1.2 | Java program | [buildSrc/src/main/java/org/opensearch/gradle/http/WaitForHttpResource.java:246](https://github.com/opensearch-project/OpenSearch/blob/8f41a7a09efd4fc25dfb52f8fa392a1bb930c260/buildSrc/src/main/java/org/opensearch/gradle/http/WaitForHttpResource.java#L246) |

## Libraries of cryptography

| Library | Version | Where |
|---|---|---|
| blake2 | 0.10.6 | [sandbox/libs/dataformat-native/rust/Cargo.lock:440](https://github.com/opensearch-project/OpenSearch/blob/8f41a7a09efd4fc25dfb52f8fa392a1bb930c260/sandbox/libs/dataformat-native/rust/Cargo.lock#L440) |
| blake3 | 1.8.5 | [sandbox/libs/dataformat-native/rust/Cargo.lock:449](https://github.com/opensearch-project/OpenSearch/blob/8f41a7a09efd4fc25dfb52f8fa392a1bb930c260/sandbox/libs/dataformat-native/rust/Cargo.lock#L449) |
| Bouncy Castle FIPS for Java (org.bouncycastle:bc-fips) | 2.1.3 (asked for) | [gradle/libs.versions.toml:124](https://github.com/opensearch-project/OpenSearch/blob/8f41a7a09efd4fc25dfb52f8fa392a1bb930c260/gradle/libs.versions.toml#L124) |
| Bouncy Castle FIPS for Java (org.bouncycastle:bc-fips) | not named there | [client/rest-high-level/build.gradle:70](https://github.com/opensearch-project/OpenSearch/blob/8f41a7a09efd4fc25dfb52f8fa392a1bb930c260/client/rest-high-level/build.gradle#L70)<br>[client/rest-http-client/build.gradle:32](https://github.com/opensearch-project/OpenSearch/blob/8f41a7a09efd4fc25dfb52f8fa392a1bb930c260/client/rest-http-client/build.gradle#L32)<br>[client/rest/build.gradle:55](https://github.com/opensearch-project/OpenSearch/blob/8f41a7a09efd4fc25dfb52f8fa392a1bb930c260/client/rest/build.gradle#L55)<br>and 16 more |
| Bouncy Castle FIPS for Java (org.bouncycastle:bcpg-fips) | 2.1.14 (asked for) | [gradle/libs.versions.toml:127](https://github.com/opensearch-project/OpenSearch/blob/8f41a7a09efd4fc25dfb52f8fa392a1bb930c260/gradle/libs.versions.toml#L127) |
| Bouncy Castle FIPS for Java (org.bouncycastle:bcpg-fips) | not named there | [distribution/tools/plugin-cli/build.gradle:42](https://github.com/opensearch-project/OpenSearch/blob/8f41a7a09efd4fc25dfb52f8fa392a1bb930c260/distribution/tools/plugin-cli/build.gradle#L42) |
| Bouncy Castle FIPS for Java (org.bouncycastle:bcpkix-fips) | 2.1.13 (asked for) | [gradle/libs.versions.toml:126](https://github.com/opensearch-project/OpenSearch/blob/8f41a7a09efd4fc25dfb52f8fa392a1bb930c260/gradle/libs.versions.toml#L126) |
| Bouncy Castle FIPS for Java (org.bouncycastle:bcpkix-fips) | not named there | [libs/ssl-config/build.gradle:39](https://github.com/opensearch-project/OpenSearch/blob/8f41a7a09efd4fc25dfb52f8fa392a1bb930c260/libs/ssl-config/build.gradle#L39)<br>[modules/reindex/build.gradle:72](https://github.com/opensearch-project/OpenSearch/blob/8f41a7a09efd4fc25dfb52f8fa392a1bb930c260/modules/reindex/build.gradle#L72)<br>[plugins/transport-reactor-netty4/build.gradle:58](https://github.com/opensearch-project/OpenSearch/blob/8f41a7a09efd4fc25dfb52f8fa392a1bb930c260/plugins/transport-reactor-netty4/build.gradle#L58) |
| Bouncy Castle FIPS for Java (org.bouncycastle:bctls-fips) | 2.1.25 (asked for) | [gradle/libs.versions.toml:125](https://github.com/opensearch-project/OpenSearch/blob/8f41a7a09efd4fc25dfb52f8fa392a1bb930c260/gradle/libs.versions.toml#L125) |
| Bouncy Castle FIPS for Java (org.bouncycastle:bctls-fips) | not named there | [client/rest-high-level/build.gradle:71](https://github.com/opensearch-project/OpenSearch/blob/8f41a7a09efd4fc25dfb52f8fa392a1bb930c260/client/rest-high-level/build.gradle#L71)<br>[client/rest-http-client/build.gradle:33](https://github.com/opensearch-project/OpenSearch/blob/8f41a7a09efd4fc25dfb52f8fa392a1bb930c260/client/rest-http-client/build.gradle#L33)<br>[client/rest/build.gradle:56](https://github.com/opensearch-project/OpenSearch/blob/8f41a7a09efd4fc25dfb52f8fa392a1bb930c260/client/rest/build.gradle#L56)<br>and 13 more |
| Bouncy Castle FIPS for Java (org.bouncycastle:bcutil-fips) | 2.1.8 (asked for) | [gradle/libs.versions.toml:128](https://github.com/opensearch-project/OpenSearch/blob/8f41a7a09efd4fc25dfb52f8fa392a1bb930c260/gradle/libs.versions.toml#L128) |
| Bouncy Castle FIPS for Java (org.bouncycastle:bcutil-fips) | not named there | [client/rest-high-level/build.gradle:72](https://github.com/opensearch-project/OpenSearch/blob/8f41a7a09efd4fc25dfb52f8fa392a1bb930c260/client/rest-high-level/build.gradle#L72)<br>[client/rest-http-client/build.gradle:34](https://github.com/opensearch-project/OpenSearch/blob/8f41a7a09efd4fc25dfb52f8fa392a1bb930c260/client/rest-http-client/build.gradle#L34)<br>[client/rest/build.gradle:57](https://github.com/opensearch-project/OpenSearch/blob/8f41a7a09efd4fc25dfb52f8fa392a1bb930c260/client/rest/build.gradle#L57)<br>and 13 more |
| chacha20 | 0.10.0 | [sandbox/libs/dataformat-native/rust/Cargo.lock:565](https://github.com/opensearch-project/OpenSearch/blob/8f41a7a09efd4fc25dfb52f8fa392a1bb930c260/sandbox/libs/dataformat-native/rust/Cargo.lock#L565) |
| md-5 | 0.10.6 | [sandbox/libs/dataformat-native/rust/Cargo.lock:2609](https://github.com/opensearch-project/OpenSearch/blob/8f41a7a09efd4fc25dfb52f8fa392a1bb930c260/sandbox/libs/dataformat-native/rust/Cargo.lock#L2609) |
| md-5 | 0.11.0 | [sandbox/libs/dataformat-native/rust/Cargo.lock:2619](https://github.com/opensearch-project/OpenSearch/blob/8f41a7a09efd4fc25dfb52f8fa392a1bb930c260/sandbox/libs/dataformat-native/rust/Cargo.lock#L2619) |
| Nimbus JOSE + JWT | 10.5 (asked for) | [plugins/repository-azure/build.gradle:67](https://github.com/opensearch-project/OpenSearch/blob/8f41a7a09efd4fc25dfb52f8fa392a1bb930c260/plugins/repository-azure/build.gradle#L67) |
| ring | 0.17.14 | [sandbox/libs/dataformat-native/rust/Cargo.lock:3669](https://github.com/opensearch-project/OpenSearch/blob/8f41a7a09efd4fc25dfb52f8fa392a1bb930c260/sandbox/libs/dataformat-native/rust/Cargo.lock#L3669) |
| rustls | 0.23.40 | [sandbox/libs/dataformat-native/rust/Cargo.lock:3721](https://github.com/opensearch-project/OpenSearch/blob/8f41a7a09efd4fc25dfb52f8fa392a1bb930c260/sandbox/libs/dataformat-native/rust/Cargo.lock#L3721) |
| rustls-webpki | 0.103.13 | [sandbox/libs/dataformat-native/rust/Cargo.lock:3757](https://github.com/opensearch-project/OpenSearch/blob/8f41a7a09efd4fc25dfb52f8fa392a1bb930c260/sandbox/libs/dataformat-native/rust/Cargo.lock#L3757) |
| schannel | 0.1.29 | [sandbox/libs/dataformat-native/rust/Cargo.lock:3801](https://github.com/opensearch-project/OpenSearch/blob/8f41a7a09efd4fc25dfb52f8fa392a1bb930c260/sandbox/libs/dataformat-native/rust/Cargo.lock#L3801) |
| security-framework | 3.7.0 | [sandbox/libs/dataformat-native/rust/Cargo.lock:3840](https://github.com/opensearch-project/OpenSearch/blob/8f41a7a09efd4fc25dfb52f8fa392a1bb930c260/sandbox/libs/dataformat-native/rust/Cargo.lock#L3840) |
| security-framework-sys | 2.17.0 | [sandbox/libs/dataformat-native/rust/Cargo.lock:3853](https://github.com/opensearch-project/OpenSearch/blob/8f41a7a09efd4fc25dfb52f8fa392a1bb930c260/sandbox/libs/dataformat-native/rust/Cargo.lock#L3853) |
| sha1 | 0.11.0 | [sandbox/libs/dataformat-native/rust/Cargo.lock:3971](https://github.com/opensearch-project/OpenSearch/blob/8f41a7a09efd4fc25dfb52f8fa392a1bb930c260/sandbox/libs/dataformat-native/rust/Cargo.lock#L3971) |
| sha2 | 0.10.9 | [sandbox/libs/dataformat-native/rust/Cargo.lock:3982](https://github.com/opensearch-project/OpenSearch/blob/8f41a7a09efd4fc25dfb52f8fa392a1bb930c260/sandbox/libs/dataformat-native/rust/Cargo.lock#L3982) |
| sha2 | 0.11.0 | [sandbox/libs/dataformat-native/rust/Cargo.lock:3993](https://github.com/opensearch-project/OpenSearch/blob/8f41a7a09efd4fc25dfb52f8fa392a1bb930c260/sandbox/libs/dataformat-native/rust/Cargo.lock#L3993) |
| tiny-keccak | 2.0.2 | [sandbox/libs/dataformat-native/rust/Cargo.lock:4271](https://github.com/opensearch-project/OpenSearch/blob/8f41a7a09efd4fc25dfb52f8fa392a1bb930c260/sandbox/libs/dataformat-native/rust/Cargo.lock#L4271) |

See [about these files](../../../README.md#about-these-files).
