# Practice folder for the course "Cryptography Bill of Materials (CBOM)"

A small made-up web shop to scan, so that everybody who takes the course at Quantum Sequrity Academy gets the same result as the text.

Everything here is made up: the Example Shop, its programs and its settings. `shop.example` is a name and `192.0.2.10` an address that are kept free for examples, so nobody has them. There is no private key and no real password in this folder. Nobody has to run the programs, and nobody should copy the settings: some of them are old on purpose.

| Folder | What it is | Used in |
|---|---|---|
| `gateway` | The example of Chapter 4: a small, complete CBOM of a made-up device, and the same file with one mistake in it | Chapter 4 |
| `shop` | The shop: settings of its web server and of SSH, three small programs with a test, a list of packages, two certificates | Chapters 5 to 10 |
| `network` | What a network scanner saw at the shop, and a recording of two connections | Chapter 6 |
| `change` | A new program and a repaired settings file, to compare before and after | Chapter 8 |
| `policy` | The rules of the shop: which algorithms it does not want any more | Chapter 8 |
| `sbom` | The software of the shop as a list of parts (SBOM) | Chapter 10 |
| `warehouse` | The second system of the shop: a database and a small program | Chapter 10 |

## Where the files come from

* `shop/certs` holds two public root certificates of Let's Encrypt, ISRG Root X1 and ISRG Root X2, from https://letsencrypt.org/certificates/. They are public and no secret.
* `network` was made in a closed test network on one device, with the settings files of `shop/etc`: nginx 1.30.9, OpenSSH 10.3 and OpenSSL 3.5.10, looked at by nmap 7.99 and recorded by tcpdump. One more program answered on port 9443. The certificate in the recording is a test certificate of the OpenSSL project.
* The rest was written for this course by Quantum Sequrity.

## Licence

CC0 1.0 (see `LICENSE`): use, change and share what we wrote here as you like. The certificates and the names of other projects belong to their owners.
