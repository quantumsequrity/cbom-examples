# Apache Kafka 4.4.0

The cryptography in the source of [Apache Kafka](https://github.com/apache/kafka) 4.4.0, listed with [qnsqy-cbom](https://github.com/quantumsequrity/qnsqy-cbom) 1.2.0 on 30 December 2026.

**[kafka.cbom.json](kafka.cbom.json)** is the list as a CycloneDX 1.7 file. The tables below leave out tests.

Make it yourself:

```
git clone --depth 1 --branch 4.4.0 https://github.com/apache/kafka
npx qnsqy-cbom scan kafka --target-name "Apache Kafka" --target-version 4.4.0 --output kafka.cbom.json
```

## Algorithms

| Algorithm | Where |
|---|---|
| ECDSA-SHA-256 | [clients/src/main/java/org/apache/kafka/common/security/oauthbearer/internals/secured/assertion/AssertionUtils.java:116](https://github.com/apache/kafka/blob/1156b2752aaa28eafc0b4c4d387e63356793268d/clients/src/main/java/org/apache/kafka/common/security/oauthbearer/internals/secured/assertion/AssertionUtils.java#L116) |
| HMAC-SHA-512 | [metadata/src/main/java/org/apache/kafka/controller/DelegationTokenControlManager.java:136](https://github.com/apache/kafka/blob/1156b2752aaa28eafc0b4c4d387e63356793268d/metadata/src/main/java/org/apache/kafka/controller/DelegationTokenControlManager.java#L136)<br>[server-common/src/main/java/org/apache/kafka/security/DelegationTokenManager.java:61](https://github.com/apache/kafka/blob/1156b2752aaa28eafc0b4c4d387e63356793268d/server-common/src/main/java/org/apache/kafka/security/DelegationTokenManager.java#L61)<br>[server-common/src/main/java/org/apache/kafka/security/DelegationTokenManager.java:66](https://github.com/apache/kafka/blob/1156b2752aaa28eafc0b4c4d387e63356793268d/server-common/src/main/java/org/apache/kafka/security/DelegationTokenManager.java#L66) |
| RSA-PKCS1-1.5-SHA-256 | [clients/src/main/java/org/apache/kafka/common/security/oauthbearer/internals/secured/assertion/AssertionUtils.java:112](https://github.com/apache/kafka/blob/1156b2752aaa28eafc0b4c4d387e63356793268d/clients/src/main/java/org/apache/kafka/common/security/oauthbearer/internals/secured/assertion/AssertionUtils.java#L112) |
| SHA-256 | [clients/src/main/java/org/apache/kafka/common/security/ssl/CommonNameLoggingTrustManagerFactoryWrapper.java:183](https://github.com/apache/kafka/blob/1156b2752aaa28eafc0b4c4d387e63356793268d/clients/src/main/java/org/apache/kafka/common/security/ssl/CommonNameLoggingTrustManagerFactoryWrapper.java#L183)<br>[gradlew:218](https://github.com/apache/kafka/blob/1156b2752aaa28eafc0b4c4d387e63356793268d/gradlew#L218) |
| SHA-512 | [release/gpg.py:87](https://github.com/apache/kafka/blob/1156b2752aaa28eafc0b4c4d387e63356793268d/release/gpg.py#L87) |

## TLS settings

| Protocol | Set in | Where |
|---|---|---|
| TLS | Java program | [clients/src/main/java/org/apache/kafka/common/security/ssl/DefaultSslEngineFactory.java:191](https://github.com/apache/kafka/blob/1156b2752aaa28eafc0b4c4d387e63356793268d/clients/src/main/java/org/apache/kafka/common/security/ssl/DefaultSslEngineFactory.java#L191) |
| TLS | Java program | [clients/src/main/java/org/apache/kafka/common/security/ssl/DefaultSslEngineFactory.java:243](https://github.com/apache/kafka/blob/1156b2752aaa28eafc0b4c4d387e63356793268d/clients/src/main/java/org/apache/kafka/common/security/ssl/DefaultSslEngineFactory.java#L243) |
| TLS | Java program | [clients/src/main/java/org/apache/kafka/common/security/ssl/DefaultSslEngineFactory.java:245](https://github.com/apache/kafka/blob/1156b2752aaa28eafc0b4c4d387e63356793268d/clients/src/main/java/org/apache/kafka/common/security/ssl/DefaultSslEngineFactory.java#L245) |

See [about these files](../../../README.md#about-these-files).
