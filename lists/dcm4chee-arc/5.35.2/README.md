# dcm4chee-arc-light 5.35.2

The cryptography in the source of [dcm4chee-arc-light](https://github.com/dcm4che/dcm4chee-arc-light) 5.35.2, listed with [qnsqy-cbom](https://github.com/quantumsequrity/qnsqy-cbom) 1.2.0 on 30 December 2026.

**[dcm4chee-arc.cbom.json](dcm4chee-arc.cbom.json)** is the list as a CycloneDX 1.7 file. The tables below leave out tests and documentation. The file has these places too, and also 2 certificates and 2 public keys, which the tables do not show.

Make it yourself:

```
git clone --depth 1 --branch 5.35.2 https://github.com/dcm4che/dcm4chee-arc-light
npx qnsqy-cbom scan dcm4chee-arc-light --target-name dcm4chee-arc-light --target-version 5.35.2 --output dcm4chee-arc.cbom.json
```

## Algorithms

| Algorithm | Where |
|---|---|
| AES-256-CBC | [dcm4chee-arc-assembly/src/main/resources/configuration/keystores/cacerts.p12](https://github.com/dcm4che/dcm4chee-arc-light/blob/7fd8992f0190dc26112848351f24aa4dcb79612f/dcm4chee-arc-assembly/src/main/resources/configuration/keystores/cacerts.p12) |
| HMAC-SHA-1 | [dcm4chee-arc-assembly/src/main/resources/configuration/keystores/cacerts.p12](https://github.com/dcm4che/dcm4chee-arc-light/blob/7fd8992f0190dc26112848351f24aa4dcb79612f/dcm4chee-arc-assembly/src/main/resources/configuration/keystores/cacerts.p12) |
| MD5 | `.mvn/wrapper/maven-wrapper.jar!/org/apache/maven/wrapper/PathAssembler.class` |
| PBKDF2-SHA-256 | [dcm4chee-arc-assembly/src/main/resources/configuration/keystores/cacerts.p12](https://github.com/dcm4che/dcm4chee-arc-light/blob/7fd8992f0190dc26112848351f24aa4dcb79612f/dcm4chee-arc-assembly/src/main/resources/configuration/keystores/cacerts.p12) |
| PKCS12-KDF-SHA-1 | [dcm4chee-arc-assembly/src/main/resources/configuration/keystores/cacerts.p12](https://github.com/dcm4che/dcm4chee-arc-light/blob/7fd8992f0190dc26112848351f24aa4dcb79612f/dcm4chee-arc-assembly/src/main/resources/configuration/keystores/cacerts.p12) |
| RSA-1024 | `dcm4chee-arc-assembly/src/main/resources/ldap/5.10.1/update-dev-5.10.1.ldif!/embedded-der-1` |
| RSA-2048 | `dcm4chee-arc-assembly/src/main/resources/ldap/5.6.0/update-dev-5.6.0.ldif!/embedded-der-1` |
| RSA-PKCS1-1.5-SHA-256-2048 | `dcm4chee-arc-assembly/src/main/resources/ldap/5.6.0/update-dev-5.6.0.ldif!/embedded-der-1` |
| RSA-PKCS1-1.5-SHA-512-1024 | `dcm4chee-arc-assembly/src/main/resources/ldap/5.10.1/update-dev-5.10.1.ldif!/embedded-der-1` |

## Chosen at run time

The list has the place of each of these calls. Most often the algorithm comes from a variable, a setting or a key. In the file they stand under "Unknown (chosen at run time)".

| Call | Where |
|---|---|
| `MessageDigest.getInstance` | [dcm4chee-arc-conf/src/main/java/org/dcm4chee/arc/conf/StorageDescriptor.java:284](https://github.com/dcm4che/dcm4chee-arc-light/blob/7fd8992f0190dc26112848351f24aa4dcb79612f/dcm4chee-arc-conf/src/main/java/org/dcm4chee/arc/conf/StorageDescriptor.java#L284) |

## Libraries of cryptography

| Library | Version | Where |
|---|---|---|
| @noble/hashes | 1.4.0 | [dcm4chee-arc-ui2/yarn.lock:2400](https://github.com/dcm4che/dcm4chee-arc-light/blob/7fd8992f0190dc26112848351f24aa4dcb79612f/dcm4chee-arc-ui2/yarn.lock#L2400) |
| @peculiar/x509 | 1.14.3 | [dcm4chee-arc-ui2/yarn.lock:2688](https://github.com/dcm4che/dcm4chee-arc-light/blob/7fd8992f0190dc26112848351f24aa4dcb79612f/dcm4chee-arc-ui2/yarn.lock#L2688) |
| jose | 6.2.3 | [dcm4chee-arc-ui2/yarn.lock:5709](https://github.com/dcm4che/dcm4chee-arc-light/blob/7fd8992f0190dc26112848351f24aa4dcb79612f/dcm4chee-arc-ui2/yarn.lock#L5709) |
| js-sha256 | 0.11.1 | [dcm4chee-arc-ui2/yarn.lock:5714](https://github.com/dcm4che/dcm4chee-arc-light/blob/7fd8992f0190dc26112848351f24aa4dcb79612f/dcm4chee-arc-ui2/yarn.lock#L5714) |
| pkijs | 3.4.0 | [dcm4chee-arc-ui2/yarn.lock:6762](https://github.com/dcm4che/dcm4chee-arc-light/blob/7fd8992f0190dc26112848351f24aa4dcb79612f/dcm4chee-arc-ui2/yarn.lock#L6762) |
| selfsigned | 5.5.0 | [dcm4chee-arc-ui2/yarn.lock:7337](https://github.com/dcm4che/dcm4chee-arc-light/blob/7fd8992f0190dc26112848351f24aa4dcb79612f/dcm4chee-arc-ui2/yarn.lock#L7337) |

See [about these files](../../../README.md#about-these-files).
