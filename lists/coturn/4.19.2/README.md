# coturn 4.19.2

The cryptography in the source of [coturn](https://github.com/coturn/coturn) 4.19.2, listed with [qnsqy-cbom](https://github.com/quantumsequrity/qnsqy-cbom) 1.2.0 on 30 December 2026.

**[coturn.cbom.json](coturn.cbom.json)** is the list as a CycloneDX 1.7 file. The tables below leave out tests and examples. The file has these places too, and also `Unknown (PEM block DH PARAMETERS not read)`, which the tables do not show.

Make it yourself:

```
git clone --depth 1 --branch 4.19.2 https://github.com/coturn/coturn
npx qnsqy-cbom scan coturn --target-name coturn --target-version 4.19.2 --output coturn.cbom.json
```

## Algorithms

| Algorithm | Where |
|---|---|
| AES-128 | [src/apps/relay/dbdrivers/dbd_mysql.c:102](https://github.com/coturn/coturn/blob/32d62f3be6180bd9e870e5d5bb4c047075b4627c/src/apps/relay/dbdrivers/dbd_mysql.c#L102) |
| AES-128-CTR | [src/apps/relay/mainrelay.c:1959](https://github.com/coturn/coturn/blob/32d62f3be6180bd9e870e5d5bb4c047075b4627c/src/apps/relay/mainrelay.c#L1959)<br>[src/apps/relay/mainrelay.c:2079](https://github.com/coturn/coturn/blob/32d62f3be6180bd9e870e5d5bb4c047075b4627c/src/apps/relay/mainrelay.c#L2079) |
| AES-128-GCM | [src/client/ns_turn_msg.c:2488](https://github.com/coturn/coturn/blob/32d62f3be6180bd9e870e5d5bb4c047075b4627c/src/client/ns_turn_msg.c#L2488) |
| AES-256-GCM | [src/client/ns_turn_msg.c:2490](https://github.com/coturn/coturn/blob/32d62f3be6180bd9e870e5d5bb4c047075b4627c/src/client/ns_turn_msg.c#L2490) |
| FFDH | [src/apps/relay/mainrelay.c:4086](https://github.com/coturn/coturn/blob/32d62f3be6180bd9e870e5d5bb4c047075b4627c/src/apps/relay/mainrelay.c#L4086)<br>[src/apps/relay/mainrelay.c:4131](https://github.com/coturn/coturn/blob/32d62f3be6180bd9e870e5d5bb4c047075b4627c/src/apps/relay/mainrelay.c#L4131)<br>[src/apps/relay/mainrelay.c:4185](https://github.com/coturn/coturn/blob/32d62f3be6180bd9e870e5d5bb4c047075b4627c/src/apps/relay/mainrelay.c#L4185) |
| FFDH-1066 | [src/apps/relay/mainrelay.c:4107](https://github.com/coturn/coturn/blob/32d62f3be6180bd9e870e5d5bb4c047075b4627c/src/apps/relay/mainrelay.c#L4107) |
| HMAC-SHA-1 | [src/apps/relay/dtls_listener.c:343](https://github.com/coturn/coturn/blob/32d62f3be6180bd9e870e5d5bb4c047075b4627c/src/apps/relay/dtls_listener.c#L343)<br>[src/client/ns_turn_msg.c:205](https://github.com/coturn/coturn/blob/32d62f3be6180bd9e870e5d5bb4c047075b4627c/src/client/ns_turn_msg.c#L205) |
| HMAC-SHA-256 | [src/client/ns_turn_msg.c:180](https://github.com/coturn/coturn/blob/32d62f3be6180bd9e870e5d5bb4c047075b4627c/src/client/ns_turn_msg.c#L180) |
| HMAC-SHA-384 | [src/client/ns_turn_msg.c:189](https://github.com/coturn/coturn/blob/32d62f3be6180bd9e870e5d5bb4c047075b4627c/src/client/ns_turn_msg.c#L189) |
| HMAC-SHA-512 | [src/client/ns_turn_msg.c:198](https://github.com/coturn/coturn/blob/32d62f3be6180bd9e870e5d5bb4c047075b4627c/src/client/ns_turn_msg.c#L198) |
| MD5 | [src/client/ns_turn_msg.c:404](https://github.com/coturn/coturn/blob/32d62f3be6180bd9e870e5d5bb4c047075b4627c/src/client/ns_turn_msg.c#L404)<br>[src/client/ns_turn_msg.c:424](https://github.com/coturn/coturn/blob/32d62f3be6180bd9e870e5d5bb4c047075b4627c/src/client/ns_turn_msg.c#L424) |
| SHA-1 | [src/client/ns_turn_msg.c:472](https://github.com/coturn/coturn/blob/32d62f3be6180bd9e870e5d5bb4c047075b4627c/src/client/ns_turn_msg.c#L472) |
| SHA-256 | [src/client/ns_turn_msg.c:255](https://github.com/coturn/coturn/blob/32d62f3be6180bd9e870e5d5bb4c047075b4627c/src/client/ns_turn_msg.c#L255)<br>[src/client/ns_turn_msg.c:364](https://github.com/coturn/coturn/blob/32d62f3be6180bd9e870e5d5bb4c047075b4627c/src/client/ns_turn_msg.c#L364)<br>[src/client/ns_turn_msg.c:470](https://github.com/coturn/coturn/blob/32d62f3be6180bd9e870e5d5bb4c047075b4627c/src/client/ns_turn_msg.c#L470)<br>and 1 more |
| SHA-384 | [src/client/ns_turn_msg.c:377](https://github.com/coturn/coturn/blob/32d62f3be6180bd9e870e5d5bb4c047075b4627c/src/client/ns_turn_msg.c#L377) |
| SHA-512 | [src/client/ns_turn_msg.c:390](https://github.com/coturn/coturn/blob/32d62f3be6180bd9e870e5d5bb4c047075b4627c/src/client/ns_turn_msg.c#L390) |

## TLS settings

| Protocol | Set in | Where |
|---|---|---|
| TLS | C program | [src/apps/relay/mainrelay.c:4267](https://github.com/coturn/coturn/blob/32d62f3be6180bd9e870e5d5bb4c047075b4627c/src/apps/relay/mainrelay.c#L4267) |
| TLS | C program | [src/apps/uclient/mainuclient.c:638](https://github.com/coturn/coturn/blob/32d62f3be6180bd9e870e5d5bb4c047075b4627c/src/apps/uclient/mainuclient.c#L638) |
| TLS 1.0, 1.1, 1.2 and 1.3 | C program | [src/apps/relay/mainrelay.c:4510](https://github.com/coturn/coturn/blob/32d62f3be6180bd9e870e5d5bb4c047075b4627c/src/apps/relay/mainrelay.c#L4510) |
| TLS 1.1, 1.2 and 1.3 | C program | [src/apps/relay/mainrelay.c:4513](https://github.com/coturn/coturn/blob/32d62f3be6180bd9e870e5d5bb4c047075b4627c/src/apps/relay/mainrelay.c#L4513) |
| TLS 1.3 | C program | [src/apps/relay/mainrelay.c:4516](https://github.com/coturn/coturn/blob/32d62f3be6180bd9e870e5d5bb4c047075b4627c/src/apps/relay/mainrelay.c#L4516) |

## Libraries of cryptography

| Library | Version | Where |
|---|---|---|
| OpenSSL | not named there | [vcpkg.json:13](https://github.com/coturn/coturn/blob/32d62f3be6180bd9e870e5d5bb4c047075b4627c/vcpkg.json#L13) |

See [about these files](../../../README.md#about-these-files).
