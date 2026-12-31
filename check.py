"""Check the snapshot offline. Optionally compare it with a local site catalog."""
import argparse
import json
import re
from collections import Counter
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent
README = ROOT / "README.md"
AREAS = {
    "Migration & readiness": "Find cryptography, compare inventories or prepare evidence.",
    "PQ cryptography": "Use post-quantum primitives, tokens and file formats.",
    "Interoperability": "Work with protocols and encodings across applications.",
    "Conformance": "Check data formats, certificates and test vectors.",
    "Quantum-inspired": "Model optimisation problems and compare solvers with classical baselines.",
}


def read():
    return json.loads((ROOT / "packages.json").read_text(encoding="utf-8"))


def validate(data):
    date.fromisoformat(data["as_of"])
    if data["schema"] != 1 or not re.fullmatch("[a-f0-9]{40}", data["catalog_commit"]):
        raise ValueError("Invalid schema or commit")
    seen, repos = set(), set()
    for p in data["packages"]:
        name = p["name"]
        if name in seen or p["repository"].lower() in repos:
            raise ValueError(f"Duplicate package or repository for {name}")
        seen.add(name)
        repos.add(p["repository"].lower())
        prefix = ""
        if p["ecosystem"] == "python":
            slug = name.removeprefix("pqblocks-")
            valid = name.startswith("pqblocks-") and p["registry"] == f"https://pypi.org/project/{name}/"
        elif p["ecosystem"] == "npm":
            slug = name.removeprefix("@pqblocks/")
            valid = name.startswith("@pqblocks/") and p["registry"] == f"https://www.npmjs.com/package/{name}"
        elif p["ecosystem"] == "rust":
            slug = name.removeprefix("pqblocks-")
            prefix = "rust/"
            valid = name.startswith("pqblocks-") and p["registry"] == f"https://crates.io/crates/{name}"
        else:
            raise ValueError("Unknown ecosystem")
        if not (valid and re.fullmatch("[a-z0-9]+(-[a-z0-9]+)*", slug)
                and p["docs"] == f"https://docs.pqblocks.org/packages/{prefix}{slug}/"
                and re.fullmatch(r"https://github\.com/PQBlocks/[a-z0-9-]+", p["repository"])
                and re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+", p["version"])
                and p["area"] in AREAS
                and re.fullmatch(r"[A-Za-z0-9 ,.+/()-]{10,180}", p["description"])):
            raise ValueError(f"Check record for {name}")
    if not seen:
        raise ValueError("Empty catalog")


def rust_area(name):
    return {"pqblocks-verify": "PQ cryptography", "pqblocks-spki": "Interoperability",
            "pqblocks-tls-evidence": "Migration & readiness"}[name]


def compare(data, upstream):
    expected = Counter((p["import_npm"] if p["ecosystem"] == "npm" else p["package"],
                        p["version"], p["url"], p["area"], p["ecosystem"])
                       for p in upstream["packages"])
    expected.update((p["package"], p["version"], p["url"], rust_area(p["package"]), "rust")
                    for p in upstream.get("rust", []))
    actual = Counter((p["name"], p["version"], p["repository"], p["area"], p["ecosystem"])
                     for p in data["packages"])
    if expected != actual:
        raise ValueError(f"Missing {expected - actual}, unexpected {actual - expected}")


def render(data):
    rows = data["packages"]
    counts = Counter(p["ecosystem"] for p in rows)
    url = f"https://github.com/PQBlocks/pqblocks.github.io/blob/{data['catalog_commit']}/docs/catalog.json"
    lines = [
        "# PQBlocks package index", "",
        f"**{len(rows)} packages** · {counts['python']} Python · {counts['npm']} npm · {counts['rust']} Rust · Snapshot {data['as_of']}", "",
        "Choose a task, then use the package link for its source, the version for its registry or the guide for examples and limits.", "",
        "[Download JSON](packages.json) · [Browse recipes](https://docs.pqblocks.org/recipes/) · [Suggest a correction](CONTRIBUTING.md)", "",
        "## Where to start", "",
        "| Task | Packages |", "| --- | ---: |",
    ]
    for area, text in AREAS.items():
        anchor = area.lower().replace("&", "").replace(" ", "-")
        lines.append(f"| [{text}](#{anchor}) | {sum(p['area'] == area for p in rows)} |")
    lines.extend(["", "A CBOM is a cryptographic bill of materials. QUBO stands for quadratic unconstrained binary optimisation. The optimisation section includes classical comparison methods.", ""])
    for area in AREAS:
        lines.extend([f"## {area}", "", "| Package | Snapshot release | Purpose | Docs |", "| --- | --- | --- | --- |"])
        for p in sorted(rows, key=lambda p: p["name"]):
            if p["area"] == area:
                registry = {"python": "PyPI", "npm": "npm", "rust": "crates.io"}[p["ecosystem"]]
                suffix = {"PyPI": "{}/", "npm": "/v/{}", "crates.io": "/{}"}[registry]
                link = p["registry"] + suffix.format(p["version"])
                lines.append(f"| [{p['name']}]({p['repository']}) | [{registry} {p['version']}]({link}) | {p['description']} | [Guide]({p['docs']}) |")
        lines.append("")
    lines.extend(["## Use the data", "",
                  "The JSON contains exact distribution names, versions, ecosystems, task areas, descriptions and links. Pin a commit for reproducible use.", "",
                  "```sh", """python3 -c 'import json; print([p["name"] for p in json.load(open("packages.json"))["packages"] if p["ecosystem"] == "npm"])'""", "```", "",
                  f"Scope covers all distributions in the [pinned PQBlocks catalog]({url}). Versions identify a release at the snapshot date. Packages have separate repositories, requirements and support policies. Inclusion says nothing about independent audit, certification or suitability for a particular deployment.", "",
                  "[Apache-2.0](LICENSE) · [Security reporting](https://github.com/PQBlocks/.github/blob/main/SECURITY.md)", ""])
    return "\n".join(lines)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--catalog", type=Path)
    args = parser.parse_args()
    data = read()
    validate(data)
    if args.catalog:
        compare(data, json.loads(args.catalog.read_text(encoding="utf-8")))
    output = render(data)
    if args.write:
        README.write_text(output, encoding="utf-8")
    elif README.read_text(encoding="utf-8") != output:
        raise SystemExit("README differs. Run python3 check.py --write")
    print(f"Checked {len(data['packages'])} records")
