#!/usr/bin/env python3
"""Check identifiers.csv and ssh.json against the official lists, the documents and the registry of CycloneDX.

    python3 check.py FOLDER

FOLDER keeps the files that are loaded (about 7 MB). A second run reads them from there.
Needs Python 3.9 or newer and nothing else. Exit code 0: everything fits.
"""
import base64
import csv
import hashlib
import html
import io
import itertools
import json
import os
import re
import sys
import time
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
COLUMNS = ["list", "identifier", "name", "denotes", "registry", "family", "needed", "missing", "place", "source", "note"]
DENOTES = ["one algorithm", "several algorithms", "depends on the field", "key of any use", "no algorithm", "not defined"]
REGISTRY = "https://raw.githubusercontent.com/CycloneDX/specification/{}/schema/cryptography-defs.json"
BRANCHES = ["master", "2.0-dev"]
IANA = "https://www.iana.org/assignments/"
LISTS = {"JOSE": "jose/web-signature-encryption-algorithms.csv", "SSH key exchange": "ssh-parameters/ssh-parameters-16.csv",
         "SSH cipher": "ssh-parameters/ssh-parameters-17.csv", "SSH MAC": "ssh-parameters/ssh-parameters-18.csv",
         "SSH public key": "ssh-parameters/ssh-parameters-19.csv"}
NUMBERS = {"OID, IANA PKIX": ("1.3.6.1.5.5.7.6.", "smi-numbers/smi-numbers-1.3.6.1.5.5.7.6.csv"),
           "OID, IANA S/MIME": ("1.2.840.113549.1.9.16.3.", "smi-numbers/security-smime-3.csv")}
NIST = "https://csrc.nist.gov/projects/computer-security-objects-register/algorithm-registration"
TRANSITIONS = "https://csrc.nist.gov/csrc/media/Projects/crypto-transitions/data/crypto-status.json"
NO_TEXT = {"FIPS 46-3"}  # a scan without text


def load(folder, url):
    path = os.path.join(folder, re.sub(r"[^A-Za-z0-9.-]+", "_", url.split("//", 1)[1]))
    if not os.path.exists(path):
        for turn in range(3):
            try:
                request = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (check.py)"})
                data = urllib.request.urlopen(request, timeout=60).read()
                break
            except OSError as error:
                if turn == 2:
                    sys.exit(f"cannot load {url}: {error}")
                time.sleep(3)
        with open(path, "wb") as out:
            out.write(data)
    with open(path, encoding="utf-8-sig", errors="replace") as source:
        return source.read()


def place(row):
    """Where an identifier belongs. This follows from what it denotes and what it needs."""
    if row["denotes"] == "one algorithm":
        return "alias with parameters" if row["needed"] else "alias"
    return "protocol-specific mapping" if row["denotes"] in ("several algorithms", "depends on the field") else "no algorithm name"


# ------------------------------------------------------------ the registry
MODES = "ECB|CBC|CFB|OFB|CTR|XTS|CTS|KW|KWP"


def placeholders(registry):
    """What may stand for a {placeholder}. Hash functions and curves come from the registry itself."""
    curves = "|".join(sorted({re.escape(c["name"]) for g in registry["ellipticCurves"] for c in g["curves"]}, key=len, reverse=True))
    hashes = r"SHA-1|SHA-512/224|SHA-512/256|SHA-(?:224|256|384|512)|SHA3-(?:224|256|384|512)|SHAKE(?:128|256)|MD[245]|SM3|Ascon-Hash256"
    known = {"hashAlgorithm": hashes, "maskGenAlgorithm": f"MGF1-(?:{hashes})|SHAKE(?:128|256)", "ellipticCurve": curves,
             "namedGroup": r"(?:ffdhe|modp)\d+", "mode": MODES, "encryptionAlgorithm": rf"[A-Z0-9]+-\d+-(?:{MODES})",
             "prfFunction": f"HMAC-(?:{hashes})", "macAlgorithm": f"HMAC-(?:{hashes})", "auxFunction": hashes, "kdf": f"HKDF-(?:{hashes})",
             "kem": r"\{kem\}", "aead": r"AES-(?:128|192|256)-GCM-\d+-\d+|ChaCha20-Poly1305", "padding": "PKCS7", "authmode": "GCM|CCM"}
    return lambda name: known.get(name, r"\d+")


def expression(pattern, value):
    """A variant pattern of the registry as a regular expression."""
    out, i = "", 0
    while i < len(pattern):
        c = pattern[i]
        if c == "{":
            end = pattern.index("}", i)
            out += f"(?:{value(pattern[i + 1:end])})"
            i = end
        else:
            out += {"[": "(?:", "]": ")?", "(": "(?:", ")": ")", "|": "|"}.get(c) or re.escape(c)
        i += 1
    return re.compile(out)


def variants(registry):
    value, found = placeholders(registry), []
    for algorithm in registry["algorithms"]:
        for variant in algorithm["variant"]:
            pattern = re.sub(r"\[\([^()]*<[^()]*\)\+\]", "", variant["pattern"])  # HSS may add the names of its parts
            found.append((algorithm["family"], expression(pattern, value)))
    return found


def choices(name):
    """Every single name behind a name with a choice in round brackets."""
    parts = re.split(r"\(([^()]*)\)", name)
    parts[1::2] = [p.split("|") for p in parts[1::2]]
    parts[0::2] = [[p] for p in parts[0::2]]
    return ["".join(p) for p in itertools.product(*parts)]


def families(name, tables):
    """The families whose pattern fits all choices of a name, over the branches of the registry."""
    found = set()
    for table in tables:
        sets = [{family for family, pattern in table if pattern.fullmatch(one)} for one in choices(name)]
        found |= set.intersection(*sets)
    return sorted(found)


# ------------------------------------------------------------ the documents
def plain(text):
    """The text of an RFC or draft without the breaks of its pages."""
    text = re.sub(r"\n[^\n]*\[Page [^\n]*\]\s*\n\f?[^\n]*\n", "\n", text)
    return text.replace("\f", "")


def section(text, number):
    """One section or appendix with everything below it."""
    head = r"\n(?:Appendix )?" + re.escape(number) + r"\.?[ :]+[^\s.][^\n]*"
    heads = [m for m in re.finditer(head, text) if not re.search(r"\. ?\. ?\.|\s\d+\s*$", m.group())]
    if not heads:
        return ""
    start = heads[-1].start()
    same = number.count(".")
    for m in re.finditer(r"\n(?:Appendix )?((?:[A-Z]|\d+)(?:\.\d+)*)\.?[ :]+[A-Z][^\n]*", text[start + 5:]):
        other = m.group(1)
        if other != number and not other.startswith(number + ".") and other.count(".") <= same and not re.search(r"\. ?\. ?\.", m.group()):
            if (other[0].isdigit() and number[0].isdigit() and [int(x) for x in other.split(".")] > [int(x) for x in number.split(".")]) \
                    or (other[0].isalpha() and (not number[0].isalpha() or other > number)):
                return text[start:start + 5 + m.start()]
    return text[start:]


def address(name):
    """Where the text of an RFC or draft is."""
    return f"https://www.rfc-editor.org/rfc/rfc{name[4:]}.txt" if name.startswith("RFC ") else f"https://www.ietf.org/archive/id/{name}.txt"


def documents(folder, source):
    """The parts of the documents that a source names."""
    if source.startswith("https://"):
        url = source.replace("https://github.com/openssh/openssh-portable/blob/", "https://raw.githubusercontent.com/openssh/openssh-portable/")
        text = load(folder, url)
        return [html.unescape(re.sub(r"<[^>]*>", "", text)) if text.lstrip().startswith("<") else text]
    name, where = source.split(", ", 1)
    text = plain(load(folder, address(name)))
    return [section(text, number) for number in re.findall(r"\b(?:[A-Z]|\d+)(?:\.\d+)*\b(?!\w)", re.sub(r"sections?|appendix|and", "", where))]


def openssh(folder):
    """Every name in the tables of OpenSSH."""
    base = "https://raw.githubusercontent.com/openssh/openssh-portable/V_10_7_P2/"
    found = []
    for file in ("ssh-ed25519.c", "ssh-ed25519-sk.c", "ssh-ecdsa.c", "ssh-ecdsa-sk.c", "ssh-rsa.c", "ssh-mldsa-eddsa.c", "ssh-mldsa-ecdsa.c"):
        found += re.findall(r'/\* \.name = \*/\s*"([^"]+)"', load(folder, base + file))
    found += re.findall(r'\n\t\{ "([^"]+)",', load(folder, base + "cipher.c").split("sshcipher ciphers[] = {")[1].split("\n};")[0])
    found += re.findall(r'\n\t\{ "([^"]+)",', load(folder, base + "mac.c").split("macalg macs[] = {")[1].split("\n};")[0])
    found += re.findall(r'#define\s+KEX_\w+\s+"([^"]+)"', load(folder, base + "kex.h"))
    found += re.findall(r"kex-strict-[cs]-[\w@.-]+", load(folder, base + "kex.c"))
    return sorted(set(found))


ROOTS = {"itu-t": "0", "iso": "1", "joint-iso-itu-t": "2", "joint-iso-ccitt": "2"}
IMPORTED = {"id-pkix": "1.3.6.1.5.5.7"}  # RFC 6955 takes it from another document


def numbers(text):
    """All object identifiers that a text defines: name and number."""
    text = re.sub(r"--[^\n]*", "", text).replace(")_", ")")  # RFC 3565 has csor(3)_
    found = dict(IMPORTED)
    rules = re.findall(r"([a-zA-Z][\w-]*)\s+(?:OBJECT\s+IDENTIFIER|OID)\s*::=\s*\{([^}]*)\}", text)
    for _ in range(6):
        for name, body in rules:
            parts = []
            for token in re.sub(r"\s*\(\s*(\d+)\s*\)", r"(\1)", body).split():
                inner = re.fullmatch(r"[\w-]+\((\d+)\)", token)
                parts.append(inner.group(1) if inner else token if token.isdigit() or token == "TBD" else ROOTS.get(token) or found.get(token) or "?")
            if parts and "?" not in parts:
                found[name] = ".".join(parts)
    for name, number in re.findall(r"\n +(id-[\w-]+)\n\s+OID:\s+([\d.]+)", text):
        found[name] = number
    return found


# ------------------------------------------------------------ the entry for SSH
SLOTS = [("key-exchange", "SSH key exchange"), ("signature", "SSH public key"), ("encryption", "SSH cipher"), ("integrity", "SSH MAC")]
CURVES = {"nistp256": ("secp256r1", "256"), "nistp384": ("secp384r1", "384"), "nistp521": ("secp521r1", "512")}


def slot_of(row):
    """The slot of a name that only OpenSSH has. Its source file says it."""
    if row["list"] != "SSH, OpenSSH 10.7":
        return dict((b, a) for a, b in SLOTS).get(row["list"])
    file = row["source"].rsplit("/", 1)[1]
    return {"kex.h": "key-exchange", "kex.c": "key-exchange", "cipher.c": "encryption", "mac.c": "integrity"}.get(file, "signature")


def kerberos():
    """How a name of RFC 4462 or RFC 8732 ends when the mechanism is Kerberos V5 (1.2.840.113554.1.2.2)."""
    arcs, der = [1, 2, 840, 113554, 1, 2, 2], b""
    for arc in [40 * arcs[0] + arcs[1]] + arcs[2:]:
        part = bytes([arc & 127])
        while arc > 127:
            arc >>= 7
            part = bytes([arc & 127 | 128]) + part
        der += part
    return base64.b64encode(hashlib.md5(b"\x06" + bytes([len(der)]) + der).digest()).decode()


def composition(rows):
    """The slots of SSH in the form of the registry, from the rows."""
    slots = []
    for role, _ in SLOTS:
        options = []
        for row in rows:
            name = row["identifier"]
            if slot_of(row) != role or row["denotes"] == "not defined" or name == "gss-" or name.startswith(("ext-info-", "kex-strict-")):
                continue
            algorithms = [] if "family for" in row["missing"] else [re.sub(r"-?(?:SHA|HMAC-SHA)-\(.*", "", one) for one in row["registry"].split(" + ")]
            made = [(name, [one for one in algorithms if one])]
            if name.endswith("ecdsa-sha2-*"):  # the ones with a fixed name; ecdh-sha2-* has them as rows
                made = [(name[:-1] + curve, [f"ECDSA-{full}-SHA-{size}"]) for curve, (full, size) in CURVES.items()]
            elif name == "ecdh-sha2-*":
                continue
            elif name.startswith("gss-"):
                made = [(name[:-1] + kerberos(), algorithms)]
            for one, parts in made:
                if one not in [option["name"] for option in options]:
                    options.append({"name": one, "algorithms": parts} if parts else {"name": one})
        slots.append({"role": role, "selection": "one-of", "selectedBy": "negotiation", "selectingParty": "client", "algorithmSet": options})
    return slots


# ------------------------------------------------------------ the checks
def main():
    if len(sys.argv) != 2 or sys.argv[1].startswith("-"):
        sys.exit(__doc__)
    folder = sys.argv[1]
    os.makedirs(folder, exist_ok=True)
    wrong = []
    with open(os.path.join(HERE, "identifiers.csv"), encoding="utf-8", newline="") as source:
        reader = csv.DictReader(source)
        rows = list(reader)
        if reader.fieldnames != COLUMNS:
            sys.exit(f"identifiers.csv has other columns: {reader.fieldnames}")
    tables = [variants(json.loads(load(folder, REGISTRY.format(branch)))) for branch in BRANCHES]

    def note(row, text):
        wrong.append(f"{row['list']}: {row['identifier']} {row['name']}: {text}")

    # 1. the form of a row
    for row in rows:
        if row["denotes"] not in DENOTES:
            note(row, "unknown word in `denotes`")
        if row["place"] != place(row):
            note(row, f"`place` has to be {place(row)}")
        if " + " in row["registry"] and row["denotes"] != "several algorithms" and not (row["denotes"] == "one algorithm" and row["missing"]):
            note(row, "more than one name of the registry, and no word that the whole has none")
        if row["denotes"] == "several algorithms" and " + " not in row["registry"] and not row["missing"] and not row["needed"]:
            note(row, "several algorithms, but only one name and no word on the others")
        if row["place"] == "no algorithm name" and row["registry"]:
            note(row, "a name of the registry, although it is no algorithm")
        if row["place"] != "no algorithm name" and not row["registry"] and not row["missing"] and row["denotes"] != "several algorithms":
            note(row, "no name of the registry and no word why")
    seen = [(row["list"], row["identifier"]) for row in rows]
    wrong += [f"twice: {one}" for one in sorted({one for one in seen if seen.count(one) > 1})]

    # 2. every name is a name of the registry, and its family is right
    names = 0
    for row in rows:
        given = []
        for name in filter(None, row["registry"].split(" + ")):
            fits = families(name, tables)
            names += 1
            if not fits:
                note(row, f"{name} fits no pattern of the registry")
            given.append(fits)
        written = [part.split(" or ") for part in filter(None, row["family"].split(" + "))]
        if len(written) != len(given) or any(not set(w) <= set(g) or len(g) > 1 and w == [] for w, g in zip(written, given)):
            note(row, f"family {row['family']!r}, the registry says {given}")

    # 3. the rows and the official lists have the same names
    for title, path in LISTS.items():
        official = [line[0] for line in list(csv.reader(io.StringIO(load(folder, IANA + path))))[1:]]
        ours = [row["identifier"] for row in rows if row["list"] == title]
        wrong += [f"{title}: {name} is only in the list of IANA" for name in official if name not in ours]
        wrong += [f"{title}: {name} is not in the list of IANA" for name in ours if name not in official]
        print(f"{title}: {len(official)} names of IANA, {len(ours)} rows")
    page = html.unescape(re.sub(r"<[^>]*>", "\n", load(folder, NIST)))
    official = {name: number for name, number in numbers(page).items() if re.fullmatch(r"2\.16\.840\.1\.101\.3\.4\.[1-4]\.\d+", number)}
    ours = {row["name"]: row["identifier"] for row in rows if row["list"] == "OID, NIST"}
    wrong += [f"OID, NIST: {name} {official.get(name)} at NIST, {ours.get(name)} here" for name in sorted({**official, **ours}) if official.get(name) != ours.get(name)]
    print(f"OID, NIST: {len(official)} numbers of NIST, {len(ours)} rows")

    for title, (arc, path) in NUMBERS.items():
        official = {arc + line[0]: line[1] for line in list(csv.reader(io.StringIO(load(folder, IANA + path))))[1:] if line and line[0].isdigit()}
        ours = {row["identifier"]: row for row in rows if row["list"] == title}
        wrong += [f"{title}: {number} {name} is only in the list of IANA" for number, name in official.items() if number not in ours]
        wrong += [f"{title}: {number} is not in the list of IANA" for number in ours if number not in official]
        wrong += [f"{title}: {number} is {name} in the list of IANA" for number, name in official.items()
                  if number in ours and name != ours[number]["name"] and f"calls it {name}." not in ours[number]["note"]]
        print(f"{title}: {len(official)} numbers of IANA, {len(ours)} rows")

    ours = [row["identifier"] for row in rows if row["list"] == "SSH, OpenSSH 10.7"]
    official = openssh(folder)
    known = [row["identifier"] for row in rows if row["list"].startswith("SSH")]
    wrong += [f"OpenSSH: {name} has no row" for name in official if name not in known]
    wrong += [f"OpenSSH: {name} is not in its source" for name in ours if name not in official]
    print(f"SSH, OpenSSH 10.7: {len(official)} names in its source, {len(ours)} rows for those that IANA does not have")

    # NIST's table of transitions names an algorithm by its number, its name in JOSE and its family in the registry
    theirs, here = {}, {}
    for record in json.loads(load(folder, TRANSITIONS))["records"]:
        ids = record.get("identifiers", {})
        for one in ids.get("oid", []) + [one for one in ids.get("iana", []) if one["registry"] == "jose-alg"]:
            theirs.setdefault(one["value"], set()).update(name["family"] for name in ids.get("cyclonedx", []))
    for row in rows:
        if row["list"].startswith(("OID", "JOSE")):
            here.setdefault(row["identifier"], []).append(row)
    for name, group in theirs.items():
        if name not in here:
            wrong.append(f"transitions of NIST: {name} has no row")
        elif group and not any(row["denotes"] == "key of any use" or group & set(re.split(r" \+ | or ", row["family"])) for row in here[name]):
            wrong.append(f"transitions of NIST: {name} is {sorted(group)} there, {[row['family'] for row in here[name]]} here")
    print(f"Transitions of NIST: {len(theirs)} numbers and names of JOSE, {sum(name in here for name in theirs)} of them have a row")

    # 4. every identifier stands in the document that the row names, and every number follows from its definition
    counted = 0
    for row in rows:
        if row["source"] in NO_TEXT:
            continue
        parts = documents(folder, row["source"])
        if "" in parts:
            note(row, f"a section of {row['source']} is not there")
        word = (row["name"] or row["identifier"]).rstrip("*")
        if row["denotes"] == "not defined":
            continue
        if row["name"]:
            if not row["source"].endswith(".csv"):  # the list itself was read in part 3
                text = parts[0] if row["source"].startswith("https://") else plain(load(folder, address(row["source"].split(",")[0])))
                number = numbers(text).get(row["name"], "nothing")
                counted += number == row["identifier"]
                if number != row["identifier"] and not (number.endswith(".TBD") and row["list"] in NUMBERS and row["identifier"].startswith(number[:-3])):
                    note(row, f"the document says {number}")
        whole = re.sub(r"-\n\s+", "-", "\n".join(parts))
        end = "" if row["identifier"].endswith("*") else r"(?![\w-])"
        # RFC 5656 builds a name from a beginning and the name of a curve
        pieces = re.fullmatch(r"(ecdh-sha2-)(nistp\d+)", word)
        if not all(re.search(r"(?<![\w-])" + re.escape(piece) + ("" if piece.endswith("-") else end), whole) for piece in (pieces.groups() if pieces else [word])):
            note(row, f"not in {row['source']}")

    # 5. ssh.json says the same as the rows
    with open(os.path.join(HERE, "ssh.json"), encoding="utf-8") as source:
        slots = json.load(source)["version"][0]["composition"]
    if slots != composition(rows):
        wrong.append("ssh.json does not say what the rows say")
    options = [option for slot in slots for option in slot["algorithmSet"]]
    for option in options:
        wrong += [f"ssh.json: {option['name']}: {name} fits no pattern of the registry" for name in option.get("algorithms", []) if not families(name, tables)]
    print(f"ssh.json: {len(options)} options, {sum('algorithms' not in option for option in options)} of them only with their name")
    print(f"{len(rows)} rows, {names} names of the registry, {counted} numbers computed from their definitions")
    for line in wrong:
        print("WRONG", line)
    print("everything fits" if not wrong else f"{len(wrong)} points")
    return 1 if wrong else 0


if __name__ == "__main__":
    sys.exit(main())
