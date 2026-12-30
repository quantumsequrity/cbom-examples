# step-ca 0.31.0

The cryptography in the source of [step-ca](https://github.com/smallstep/certificates) 0.31.0, listed with [qnsqy-cbom](https://github.com/quantumsequrity/qnsqy-cbom) 1.2.0 on 30 December 2026.

**[step-ca.cbom.json](step-ca.cbom.json)** is the list as a CycloneDX 1.7 file. The tables below leave out tests, examples and the folder `scripts`. The file has these places too, and also 42 certificates and 27 public keys, which the tables do not show.

Make it yourself:

```
git clone --depth 1 --branch v0.31.0 https://github.com/smallstep/certificates
npx qnsqy-cbom scan certificates --target-name step-ca --target-version 0.31.0 --output step-ca.cbom.json
```

## Algorithms

| Algorithm | Where |
|---|---|
| EC-P-256 | [cosign.pub:1](https://github.com/smallstep/certificates/blob/ea547ee168211a4ec2bd44c647313ba9414c7295/cosign.pub#L1) |
| ECDSA | [acme/challenge.go:1857](https://github.com/smallstep/certificates/blob/ea547ee168211a4ec2bd44c647313ba9414c7295/acme/challenge.go#L1857) |
| ECDSA-P-256 | [ca/client.go:1439](https://github.com/smallstep/certificates/blob/ea547ee168211a4ec2bd44c647313ba9414c7295/ca/client.go#L1439) |
| ECDSA-P-384 | [acme/challenge.go:1350](https://github.com/smallstep/certificates/blob/ea547ee168211a4ec2bd44c647313ba9414c7295/acme/challenge.go#L1350)<br>[acme/challenge.go:1488](https://github.com/smallstep/certificates/blob/ea547ee168211a4ec2bd44c647313ba9414c7295/acme/challenge.go#L1488) |
| ECDSA-P-384-SHA-384 | [acme/challenge.go:1350](https://github.com/smallstep/certificates/blob/ea547ee168211a4ec2bd44c647313ba9414c7295/acme/challenge.go#L1350)<br>[acme/challenge.go:1488](https://github.com/smallstep/certificates/blob/ea547ee168211a4ec2bd44c647313ba9414c7295/acme/challenge.go#L1488) |
| ECDSA-SHA-256 | [ca/client.go:1453](https://github.com/smallstep/certificates/blob/ea547ee168211a4ec2bd44c647313ba9414c7295/ca/client.go#L1453) |
| Ed25519 | [acme/challenge.go:1866](https://github.com/smallstep/certificates/blob/ea547ee168211a4ec2bd44c647313ba9414c7295/acme/challenge.go#L1866) |
| HMAC-SHA-256 | [authority/provisioner/webhook.go:285](https://github.com/smallstep/certificates/blob/ea547ee168211a4ec2bd44c647313ba9414c7295/authority/provisioner/webhook.go#L285) |
| RSA-1024 | [authority/provisioner/aws_certificates.pem:6](https://github.com/smallstep/certificates/blob/ea547ee168211a4ec2bd44c647313ba9414c7295/authority/provisioner/aws_certificates.pem#L6)<br>[authority/provisioner/aws_certificates.pem:27](https://github.com/smallstep/certificates/blob/ea547ee168211a4ec2bd44c647313ba9414c7295/authority/provisioner/aws_certificates.pem#L27)<br>[authority/provisioner/aws_certificates.pem:48](https://github.com/smallstep/certificates/blob/ea547ee168211a4ec2bd44c647313ba9414c7295/authority/provisioner/aws_certificates.pem#L48)<br>and 36 more |
| RSA-2048 | [acme/challenge.go:1696](https://github.com/smallstep/certificates/blob/ea547ee168211a4ec2bd44c647313ba9414c7295/acme/challenge.go#L1696)<br>[acme/challenge.go:1718](https://github.com/smallstep/certificates/blob/ea547ee168211a4ec2bd44c647313ba9414c7295/acme/challenge.go#L1718) |
| RSA-4096 | [acme/challenge.go:1456](https://github.com/smallstep/certificates/blob/ea547ee168211a4ec2bd44c647313ba9414c7295/acme/challenge.go#L1456) |
| RSA-PKCS1-1.5-SHA-1-1024 | [authority/provisioner/aws_certificates.pem:224](https://github.com/smallstep/certificates/blob/ea547ee168211a4ec2bd44c647313ba9414c7295/authority/provisioner/aws_certificates.pem#L224)<br>[authority/provisioner/aws_certificates.pem:261](https://github.com/smallstep/certificates/blob/ea547ee168211a4ec2bd44c647313ba9414c7295/authority/provisioner/aws_certificates.pem#L261)<br>[authority/provisioner/aws_certificates.pem:319](https://github.com/smallstep/certificates/blob/ea547ee168211a4ec2bd44c647313ba9414c7295/authority/provisioner/aws_certificates.pem#L319)<br>and 6 more |
| RSA-PKCS1-1.5-SHA-256 | [acme/challenge.go:1862](https://github.com/smallstep/certificates/blob/ea547ee168211a4ec2bd44c647313ba9414c7295/acme/challenge.go#L1862) |
| RSA-PKCS1-1.5-SHA-256-1024 | [authority/provisioner/aws_certificates.pem:6](https://github.com/smallstep/certificates/blob/ea547ee168211a4ec2bd44c647313ba9414c7295/authority/provisioner/aws_certificates.pem#L6)<br>[authority/provisioner/aws_certificates.pem:27](https://github.com/smallstep/certificates/blob/ea547ee168211a4ec2bd44c647313ba9414c7295/authority/provisioner/aws_certificates.pem#L27)<br>[authority/provisioner/aws_certificates.pem:48](https://github.com/smallstep/certificates/blob/ea547ee168211a4ec2bd44c647313ba9414c7295/authority/provisioner/aws_certificates.pem#L48)<br>and 27 more |
| RSA-PKCS1-1.5-SHA-256-2048 | [acme/challenge.go:1696](https://github.com/smallstep/certificates/blob/ea547ee168211a4ec2bd44c647313ba9414c7295/acme/challenge.go#L1696) |
| RSA-PKCS1-1.5-SHA-256-4096 | [acme/challenge.go:1456](https://github.com/smallstep/certificates/blob/ea547ee168211a4ec2bd44c647313ba9414c7295/acme/challenge.go#L1456) |
| RSA-PKCS1-1.5-SHA-512-2048 | [acme/challenge.go:1718](https://github.com/smallstep/certificates/blob/ea547ee168211a4ec2bd44c647313ba9414c7295/acme/challenge.go#L1718) |
| SHA-1 | [authority/provisioner/collection.go:325](https://github.com/smallstep/certificates/blob/ea547ee168211a4ec2bd44c647313ba9414c7295/authority/provisioner/collection.go#L325) |
| SHA-256 | [acme/challenge.go:326](https://github.com/smallstep/certificates/blob/ea547ee168211a4ec2bd44c647313ba9414c7295/acme/challenge.go#L326)<br>[acme/challenge.go:392](https://github.com/smallstep/certificates/blob/ea547ee168211a4ec2bd44c647313ba9414c7295/acme/challenge.go#L392)<br>[acme/challenge.go:905](https://github.com/smallstep/certificates/blob/ea547ee168211a4ec2bd44c647313ba9414c7295/acme/challenge.go#L905)<br>and 15 more |

## TLS settings

| Protocol | Set in | Where |
|---|---|---|
| TLS | Go program | [authority/config/tls_options.go:173](https://github.com/smallstep/certificates/blob/ea547ee168211a4ec2bd44c647313ba9414c7295/authority/config/tls_options.go#L173) |
| TLS 1.2 and 1.3 | Go program | [acme/challenge.go:261](https://github.com/smallstep/certificates/blob/ea547ee168211a4ec2bd44c647313ba9414c7295/acme/challenge.go#L261)<br>[authority/http_client.go:48](https://github.com/smallstep/certificates/blob/ea547ee168211a4ec2bd44c647313ba9414c7295/authority/http_client.go#L48)<br>[authority/linkedca.go:533](https://github.com/smallstep/certificates/blob/ea547ee168211a4ec2bd44c647313ba9414c7295/authority/linkedca.go#L533)<br>and 11 more |

## Libraries of cryptography

| Library | Version | Where |
|---|---|---|
| filippo.io/edwards25519 | v1.2.0 | [go.mod:59](https://github.com/smallstep/certificates/blob/ea547ee168211a4ec2bd44c647313ba9414c7295/go.mod#L59) |
| github.com/go-jose/go-jose | v4.1.9 | [go.mod:98](https://github.com/smallstep/certificates/blob/ea547ee168211a4ec2bd44c647313ba9414c7295/go.mod#L98) |
| github.com/golang-jwt/jwt | v5.3.1 | [go.mod:103](https://github.com/smallstep/certificates/blob/ea547ee168211a4ec2bd44c647313ba9414c7295/go.mod#L103) |
| github.com/google/go-tpm | v0.9.8 | [go.mod:17](https://github.com/smallstep/certificates/blob/ea547ee168211a4ec2bd44c647313ba9414c7295/go.mod#L17) |
| github.com/smallstep/pkcs7 | v0.3.0 | [go.mod:36](https://github.com/smallstep/certificates/blob/ea547ee168211a4ec2bd44c647313ba9414c7295/go.mod#L36) |
| go.step.sm/crypto | v0.95.0 | [go.mod:40](https://github.com/smallstep/certificates/blob/ea547ee168211a4ec2bd44c647313ba9414c7295/go.mod#L40) |
| golang.org/x/crypto | v0.61.0 | [go.mod:42](https://github.com/smallstep/certificates/blob/ea547ee168211a4ec2bd44c647313ba9414c7295/go.mod#L42) |

See [about these files](../../../README.md#about-these-files).
