# Jenkins 2.580.3

The cryptography in the source of [Jenkins](https://github.com/jenkinsci/jenkins) 2.580.3, listed with [qnsqy-cbom](https://github.com/quantumsequrity/qnsqy-cbom) 1.2.0 on 30 December 2026.

**[jenkins.cbom.json](jenkins.cbom.json)** is the list as a CycloneDX 1.7 file. The tables below leave out tests. The file has these places too, and also 2 certificates and 3 public keys, which the tables do not show.

Make it yourself:

```
git clone --depth 1 --branch jenkins-2.580.3 https://github.com/jenkinsci/jenkins
npx qnsqy-cbom scan jenkins --target-name Jenkins --target-version 2.580.3 --output jenkins.cbom.json
```

## Algorithms

| Algorithm | Where |
|---|---|
| AES | [core/src/main/java/hudson/Util.java:708](https://github.com/jenkinsci/jenkins/blob/134a68096eb24391de1d12108606f268c7a95645/core/src/main/java/hudson/Util.java#L708)<br>[core/src/main/java/hudson/util/Protector.java:101](https://github.com/jenkinsci/jenkins/blob/134a68096eb24391de1d12108606f268c7a95645/core/src/main/java/hudson/util/Protector.java#L101)<br>[core/src/main/java/jenkins/security/CryptoConfidentialKey.java:46](https://github.com/jenkinsci/jenkins/blob/134a68096eb24391de1d12108606f268c7a95645/core/src/main/java/jenkins/security/CryptoConfidentialKey.java#L46)<br>and 1 more |
| FFDH | [core/src/main/java/hudson/cli/Connection.java:165](https://github.com/jenkinsci/jenkins/blob/134a68096eb24391de1d12108606f268c7a95645/core/src/main/java/hudson/cli/Connection.java#L165)<br>[core/src/main/java/hudson/cli/Connection.java:168](https://github.com/jenkinsci/jenkins/blob/134a68096eb24391de1d12108606f268c7a95645/core/src/main/java/hudson/cli/Connection.java#L168)<br>[core/src/main/java/hudson/cli/Connection.java:174](https://github.com/jenkinsci/jenkins/blob/134a68096eb24391de1d12108606f268c7a95645/core/src/main/java/hudson/cli/Connection.java#L174)<br>and 3 more |
| HMAC-SHA-256 | [core/src/main/java/jenkins/security/HMACConfidentialKey.java:118](https://github.com/jenkinsci/jenkins/blob/134a68096eb24391de1d12108606f268c7a95645/core/src/main/java/jenkins/security/HMACConfidentialKey.java#L118)<br>[core/src/main/java/jenkins/security/HMACConfidentialKey.java:134](https://github.com/jenkinsci/jenkins/blob/134a68096eb24391de1d12108606f268c7a95645/core/src/main/java/jenkins/security/HMACConfidentialKey.java#L134)<br>[core/src/main/java/jenkins/security/HMACConfidentialKey.java:138](https://github.com/jenkinsci/jenkins/blob/134a68096eb24391de1d12108606f268c7a95645/core/src/main/java/jenkins/security/HMACConfidentialKey.java#L138) |
| MD5 | [core/src/main/java/hudson/Util.java:670](https://github.com/jenkinsci/jenkins/blob/134a68096eb24391de1d12108606f268c7a95645/core/src/main/java/hudson/Util.java#L670)<br>[core/src/main/java/hudson/scheduler/Hash.java:82](https://github.com/jenkinsci/jenkins/blob/134a68096eb24391de1d12108606f268c7a95645/core/src/main/java/hudson/scheduler/Hash.java#L82) |
| PBKDF2-SHA-512 | [core/src/main/java/hudson/security/HudsonPrivateSecurityRealm.java:1095](https://github.com/jenkinsci/jenkins/blob/134a68096eb24391de1d12108606f268c7a95645/core/src/main/java/hudson/security/HudsonPrivateSecurityRealm.java#L1095)<br>[core/src/main/java/hudson/security/HudsonPrivateSecurityRealm.java:1101](https://github.com/jenkinsci/jenkins/blob/134a68096eb24391de1d12108606f268c7a95645/core/src/main/java/hudson/security/HudsonPrivateSecurityRealm.java#L1101) |
| RSA | [core/src/main/java/hudson/model/UsageStatistics.java:136](https://github.com/jenkinsci/jenkins/blob/134a68096eb24391de1d12108606f268c7a95645/core/src/main/java/hudson/model/UsageStatistics.java#L136)<br>[core/src/main/java/hudson/model/UsageStatistics.java:308](https://github.com/jenkinsci/jenkins/blob/134a68096eb24391de1d12108606f268c7a95645/core/src/main/java/hudson/model/UsageStatistics.java#L308)<br>[core/src/main/java/jenkins/security/RSAConfidentialKey.java:88](https://github.com/jenkinsci/jenkins/blob/134a68096eb24391de1d12108606f268c7a95645/core/src/main/java/jenkins/security/RSAConfidentialKey.java#L88) |
| RSA-1024 | `core/src/main/java/hudson/model/UsageStatistics.java!/embedded-hex-1` |
| RSA-2048 | [war/src/main/webapp/WEB-INF/update-center-rootCAs/jenkins-update-center-root-ca:1](https://github.com/jenkinsci/jenkins/blob/134a68096eb24391de1d12108606f268c7a95645/war/src/main/webapp/WEB-INF/update-center-rootCAs/jenkins-update-center-root-ca#L1)<br>[core/src/main/java/jenkins/security/RSAConfidentialKey.java:81](https://github.com/jenkinsci/jenkins/blob/134a68096eb24391de1d12108606f268c7a95645/core/src/main/java/jenkins/security/RSAConfidentialKey.java#L81) |
| RSA-4096 | [war/src/main/webapp/WEB-INF/update-center-rootCAs/jenkins-update-center-root-ca-2:1](https://github.com/jenkinsci/jenkins/blob/134a68096eb24391de1d12108606f268c7a95645/war/src/main/webapp/WEB-INF/update-center-rootCAs/jenkins-update-center-root-ca-2#L1) |
| RSA-PKCS1-1.5-SHA-1 | [core/src/main/java/jenkins/util/JSONSignatureValidator.java:121](https://github.com/jenkinsci/jenkins/blob/134a68096eb24391de1d12108606f268c7a95645/core/src/main/java/jenkins/util/JSONSignatureValidator.java#L121) |
| RSA-PKCS1-1.5-SHA-1-2048 | [war/src/main/webapp/WEB-INF/update-center-rootCAs/jenkins-update-center-root-ca:1](https://github.com/jenkinsci/jenkins/blob/134a68096eb24391de1d12108606f268c7a95645/war/src/main/webapp/WEB-INF/update-center-rootCAs/jenkins-update-center-root-ca#L1) |
| RSA-PKCS1-1.5-SHA-256-4096 | [war/src/main/webapp/WEB-INF/update-center-rootCAs/jenkins-update-center-root-ca-2:1](https://github.com/jenkinsci/jenkins/blob/134a68096eb24391de1d12108606f268c7a95645/war/src/main/webapp/WEB-INF/update-center-rootCAs/jenkins-update-center-root-ca-2#L1) |
| RSA-PKCS1-1.5-SHA-512 | [core/src/main/java/jenkins/util/JSONSignatureValidator.java:100](https://github.com/jenkinsci/jenkins/blob/134a68096eb24391de1d12108606f268c7a95645/core/src/main/java/jenkins/util/JSONSignatureValidator.java#L100) |
| SHA-1 | [core/src/main/java/hudson/model/UpdateCenter.java:1324](https://github.com/jenkinsci/jenkins/blob/134a68096eb24391de1d12108606f268c7a95645/core/src/main/java/hudson/model/UpdateCenter.java#L1324)<br>[core/src/main/java/hudson/model/UpdateCenter.java:1873](https://github.com/jenkinsci/jenkins/blob/134a68096eb24391de1d12108606f268c7a95645/core/src/main/java/hudson/model/UpdateCenter.java#L1873)<br>[core/src/main/java/jenkins/util/JSONSignatureValidator.java:120](https://github.com/jenkinsci/jenkins/blob/134a68096eb24391de1d12108606f268c7a95645/core/src/main/java/jenkins/util/JSONSignatureValidator.java#L120) |
| SHA-256 | [core/src/main/java/hudson/Util.java:703](https://github.com/jenkinsci/jenkins/blob/134a68096eb24391de1d12108606f268c7a95645/core/src/main/java/hudson/Util.java#L703)<br>[core/src/main/java/hudson/Util.java:2060](https://github.com/jenkinsci/jenkins/blob/134a68096eb24391de1d12108606f268c7a95645/core/src/main/java/hudson/Util.java#L2060)<br>[core/src/main/java/hudson/model/UpdateCenter.java:1325](https://github.com/jenkinsci/jenkins/blob/134a68096eb24391de1d12108606f268c7a95645/core/src/main/java/hudson/model/UpdateCenter.java#L1325)<br>and 4 more |
| SHA-512 | [core/src/main/java/hudson/model/UpdateCenter.java:1326](https://github.com/jenkinsci/jenkins/blob/134a68096eb24391de1d12108606f268c7a95645/core/src/main/java/hudson/model/UpdateCenter.java#L1326)<br>[core/src/main/java/hudson/model/UpdateCenter.java:1905](https://github.com/jenkinsci/jenkins/blob/134a68096eb24391de1d12108606f268c7a95645/core/src/main/java/hudson/model/UpdateCenter.java#L1905)<br>[core/src/main/java/jenkins/util/JSONSignatureValidator.java:99](https://github.com/jenkinsci/jenkins/blob/134a68096eb24391de1d12108606f268c7a95645/core/src/main/java/jenkins/util/JSONSignatureValidator.java#L99) |
| SHA1PRNG | [core/src/main/java/jenkins/security/ConfidentialStore.java:117](https://github.com/jenkinsci/jenkins/blob/134a68096eb24391de1d12108606f268c7a95645/core/src/main/java/jenkins/security/ConfidentialStore.java#L117) |

## Chosen at run time

The list has the place of each of these calls. Most often the algorithm comes from a variable, a setting or a key. In the file they stand under "Unknown (chosen at run time)".

| Call | Where |
|---|---|
| `Cipher.getInstance` | [core/src/main/java/hudson/cli/Connection.java:200](https://github.com/jenkinsci/jenkins/blob/134a68096eb24391de1d12108606f268c7a95645/core/src/main/java/hudson/cli/Connection.java#L200) |
| `Cipher.getInstance` | [core/src/main/java/hudson/cli/Connection.java:204](https://github.com/jenkinsci/jenkins/blob/134a68096eb24391de1d12108606f268c7a95645/core/src/main/java/hudson/cli/Connection.java#L204) |
| `Signature.getInstance` | [core/src/main/java/hudson/cli/Connection.java:249](https://github.com/jenkinsci/jenkins/blob/134a68096eb24391de1d12108606f268c7a95645/core/src/main/java/hudson/cli/Connection.java#L249) |
| `KeyFactory.getInstance` | [core/src/main/java/hudson/cli/Connection.java:262](https://github.com/jenkinsci/jenkins/blob/134a68096eb24391de1d12108606f268c7a95645/core/src/main/java/hudson/cli/Connection.java#L262) |
| `Signature.getInstance` | [core/src/main/java/hudson/cli/Connection.java:265](https://github.com/jenkinsci/jenkins/blob/134a68096eb24391de1d12108606f268c7a95645/core/src/main/java/hudson/cli/Connection.java#L265) |
| `KeyGenerator.getInstance` | [core/src/main/java/hudson/model/UsageStatistics.java:256](https://github.com/jenkinsci/jenkins/blob/134a68096eb24391de1d12108606f268c7a95645/core/src/main/java/hudson/model/UsageStatistics.java#L256) |
| `Cipher.getInstance` | [core/src/main/java/hudson/util/Secret.java:238](https://github.com/jenkinsci/jenkins/blob/134a68096eb24391de1d12108606f268c7a95645/core/src/main/java/hudson/util/Secret.java#L238) |
| `Cipher.getInstance` | [core/src/main/java/hudson/util/Secret.java:239](https://github.com/jenkinsci/jenkins/blob/134a68096eb24391de1d12108606f268c7a95645/core/src/main/java/hudson/util/Secret.java#L239) |
| `Signature.getInstance` | [core/src/main/java/jenkins/security/RSADigitalSignatureConfidentialKey.java:53](https://github.com/jenkinsci/jenkins/blob/134a68096eb24391de1d12108606f268c7a95645/core/src/main/java/jenkins/security/RSADigitalSignatureConfidentialKey.java#L53) |

## Libraries of cryptography

| Library | Version | Where |
|---|---|---|
| Apache MINA SSHD (org.apache.sshd:sshd-common) | 2.19.0 | [cli/pom.xml:44](https://github.com/jenkinsci/jenkins/blob/134a68096eb24391de1d12108606f268c7a95645/cli/pom.xml#L44) |
| Apache MINA SSHD (org.apache.sshd:sshd-core) | 2.19.0 | [cli/pom.xml:50](https://github.com/jenkinsci/jenkins/blob/134a68096eb24391de1d12108606f268c7a95645/cli/pom.xml#L50) |
| Bouncy Castle for Java | 1.85.2 | [cli/pom.xml:56](https://github.com/jenkinsci/jenkins/blob/134a68096eb24391de1d12108606f268c7a95645/cli/pom.xml#L56) |

See [about these files](../../../README.md#about-these-files).
