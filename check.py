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


def chart(data):
    """One mark per distribution, grouped by area and differentiated by shape."""
    packages = data["packages"]
    counts = Counter(p["ecosystem"] for p in packages)
    space = min(33, 425 / max(Counter(p["area"] for p in packages).values()))
    lines = ['''<svg xmlns="http://www.w3.org/2000/svg" width="880" height="338" viewBox="0 0 880 338" role="img" aria-labelledby="title desc">
  <title id="title">PQBlocks package index</title>
  <desc id="desc">Each mark is one package. Squares are Python, circles are npm, and diamonds are Rust. The README table gives the exact counts.</desc>
  <style>
    text { font-family: system-ui, sans-serif; fill: #0f172a; font-size: 18px }
    .total { font-weight: 700; font-variant-numeric: tabular-nums }
    .legend { font-size: 17px; font-weight: 600 }
    .muted { fill: #475569; font-size: 15px }
    .rule { stroke: #cbd5e1 }
    .python { fill: #08839e }
    .npm { fill: #7c3aed }
    .rust { fill: #334155 }
    .surface { fill: #f8fafc }
    @media (prefers-color-scheme: dark) {
      text { fill: #f1f5f9 } .muted { fill: #b7c2ce } .rule { stroke: #475569 }
      .python { fill: #22d3ee } .npm { fill: #a78bfa } .rust { fill: #e2e8f0 }
      .surface { fill: #161b22 }
    }
    @media (prefers-reduced-motion: no-preference) {
      .package { animation: appear .45s ease-out backwards }
      @keyframes appear { from { opacity: .3; transform: translateY(5px) } }
    }
  </style>
  <defs>
    <rect id="python" width="20" height="20" x="-10" y="-10" rx="3" class="python"/>
    <circle id="npm" r="10" class="npm"/>
    <path id="rust" d="M0 -12 12 0 0 12 -12 0Z" class="rust"/>
  </defs>
  <rect class="surface" width="880" height="338" rx="16"/>''',
             f'  <text x="30" y="44" class="total" style="font-size:26px">{len(packages)} packages</text>',
             '  <path class="rule" d="M30 68H850 M30 284H850"/>']
    for x, key, label in [(310, "python", "Python"), (510, "npm", "npm"), (696, "rust", "Rust")]:
        lines.append(f'  <use href="#{key}" x="{x}" y="36"/>')
        lines.append(f'  <text x="{x + 21}" y="42" class="legend">{counts[key]} {label}</text>')
    for index, area in enumerate(AREAS):
        y = 93 + index * 42
        group = [p for p in packages if p["area"] == area]
        lines.append(f'  <text x="30" y="{y+6}">{area.replace("&", "&amp;")}</text>')
        lines.append(f'  <text x="848" y="{y+6}" text-anchor="end" class="total">{len(group)}</text>')
        ordered = sorted(group, key=lambda p: (("python", "npm", "rust").index(p["ecosystem"]), p["name"]))
        for i, item in enumerate(ordered):
            delay = index * 170 + i * 35
            lines.append(f'  <g transform="translate({310 + i * space:.2f} {y}) scale({min(1, space/32):.3f})">'
                         f'<title>{item["name"]}</title><use class="package" href="#{item["ecosystem"]}" '
                         f'style="animation-delay:{delay}ms"/></g>')
    lines.extend(['  <text x="30" y="317" class="muted">One mark per package</text>',
                  f'  <text x="848" y="317" class="muted" text-anchor="end">Snapshot · {data["as_of"]}</text>',
                  '</svg>', ''])
    return "\n".join(lines)


def render(data):
    rows = data["packages"]
    counts = Counter(p["ecosystem"] for p in rows)
    url = f"https://github.com/PQBlocks/pqblocks.github.io/blob/{data['catalog_commit']}/docs/catalog.json"
    by_name = {p["name"]: p for p in rows}
    lines = [
        "# PQBlocks · Post Quantum Blocks", "",
        "Find an open-source library for post-quantum cryptography, migration planning or quantum-inspired optimisation. Each package links to its source, a specific release and the guide for that release family.", "",
        "[Browse packages](#browse-by-task) · [Try the signature lab](https://pqblocks.org/tools/signature-lab/) · [Recipes](https://docs.pqblocks.org/recipes/) · [Use the JSON](#use-the-data) · [Report an error](CONTRIBUTING.md)", "",
        f"![{len(rows)} packages on {data['as_of']}, including {counts['python']} Python, {counts['npm']} npm and {counts['rust']} Rust distributions. Each row shows one task area.](packages.svg)", "",
        "## Start with a question", "",
        "| What do you need to know? | Install a snapshot release | Example and limits |",
        "| --- | --- | --- |",
    ]
    for question, name, install, label in [
        ("Where does our code mention cryptography?", "pqblocks-scan", "python -m pip install {name}=={version}", "Review source matches"),
        ("Did a signed release message change?", "@pqblocks/post-quantum-verify", "npm install --save-exact {name}@{version}", "Verify a signature"),
        ("Which key exchange did rustls negotiate?", "pqblocks-tls-evidence", "cargo add {name}@={version}", "Read the connection state"),
    ]:
        if name in by_name:
            item = by_name[name]
            lines.append(f"| {question} | `{install.format(**item)}` | [{label}]({item['docs']}) |")
    lines.extend([
        "",
        "For the JavaScript example, [change one byte in the browser](https://pqblocks.org/tools/signature-lab/) or [edit the verifier on StackBlitz](https://stackblitz.com/github/PQBlocks/post-quantum-verify/tree/main/examples/signature-lab). The lab uses the optional Noble backend. Check the guide for native runtime requirements.", "",
        "## Browse by task", "",
        "| Task | Python · PyPI | JavaScript · npm | Rust · crates.io | Total |",
        "| --- | ---: | ---: | ---: | ---: |",
    ])
    for area, text in AREAS.items():
        anchor = area.lower().replace("&", "").replace(" ", "-")
        group = Counter(p["ecosystem"] for p in rows if p["area"] == area)
        lines.append(f"| [{text}](#{anchor}) | {group['python']} | {group['npm']} | {group['rust']} | **{sum(group.values())}** |")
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
                  "![Each indexed package links to source code, a release and documentation.](workflow.svg)", "",
                  "[packages.json](packages.json) contains the distribution name, version, ecosystem, task area, description and links for every row. Pin a commit for reproducible use. To list npm packages from a local checkout, run the following command.", "",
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
    for file, output in [(README, render(data)), (ROOT / "packages.svg", chart(data))]:
        if args.write:
            file.write_text(output, encoding="utf-8")
        elif file.read_text(encoding="utf-8") != output:
            raise SystemExit(f"{file.name} differs. Run python3 check.py --write")
    print(f"Checked {len(data['packages'])} records")
