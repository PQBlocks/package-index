# PQBlocks · Post Quantum Blocks

Find an open-source library for post-quantum cryptography, migration planning or quantum-inspired optimisation. Each package links to its source, a specific release and the guide for that release family.

[Browse packages](#browse-by-task) · [Try the signature lab](https://pqblocks.org/tools/signature-lab/) · [Recipes](https://docs.pqblocks.org/recipes/) · [Use the JSON](#use-the-data) · [Report an error](CONTRIBUTING.md)

![47 packages on 2026-12-31, including 37 Python, 7 npm and 3 Rust distributions. Each row shows one task area.](packages.svg)

## Start with a question

| What do you need to know? | Install a snapshot release | Example and limits |
| --- | --- | --- |
| Where does our code mention cryptography? | `python -m pip install pqblocks-scan==0.1.0` | [Review source matches](https://docs.pqblocks.org/packages/scan/) |
| Did a signed release message change? | `npm install --save-exact @pqblocks/post-quantum-verify@0.1.0` | [Verify a signature](https://docs.pqblocks.org/packages/post-quantum-verify/) |
| Which key exchange did rustls negotiate? | `cargo add pqblocks-tls-evidence@=0.1.0` | [Read the connection state](https://docs.pqblocks.org/packages/rust/tls-evidence/) |

For the JavaScript example, [change one byte in the browser](https://pqblocks.org/tools/signature-lab/) or [edit the verifier on StackBlitz](https://stackblitz.com/github/PQBlocks/post-quantum-verify/tree/main/examples/signature-lab). The lab uses the optional Noble backend. Check the guide for native runtime requirements.

## Browse by task

| Task | Python · PyPI | JavaScript · npm | Rust · crates.io | Total |
| --- | ---: | ---: | ---: | ---: |
| [Find cryptography, compare inventories or prepare evidence.](#migration--readiness) | 9 | 3 | 1 | **13** |
| [Use post-quantum primitives, tokens and file formats.](#pq-cryptography) | 9 | 1 | 1 | **11** |
| [Work with protocols and encodings across applications.](#interoperability) | 6 | 0 | 1 | **7** |
| [Check data formats, certificates and test vectors.](#conformance) | 3 | 3 | 0 | **6** |
| [Model optimisation problems and compare solvers with classical baselines.](#quantum-inspired) | 10 | 0 | 0 | **10** |

A CBOM is a cryptographic bill of materials. QUBO stands for quadratic unconstrained binary optimisation. The optimisation section includes classical comparison methods.

## Migration & readiness

| Package | Snapshot release | Purpose | Docs |
| --- | --- | --- | --- |
| [@pqblocks/cnsa2-cbom-auditor](https://github.com/PQBlocks/cnsa2-cbom-auditor) | [npm 0.1.0](https://www.npmjs.com/package/@pqblocks/cnsa2-cbom-auditor/v/0.1.0) | Generate and compare cryptographic inventories against CNSA 2.0 policy. | [Guide](https://docs.pqblocks.org/packages/cnsa2-cbom-auditor/) |
| [@pqblocks/cnsa2-pki-auditor](https://github.com/PQBlocks/cnsa2-pki-auditor) | [npm 0.1.0](https://www.npmjs.com/package/@pqblocks/cnsa2-pki-auditor/v/0.1.0) | Review an X.509 certificate estate against CNSA 2.0 policy. | [Guide](https://docs.pqblocks.org/packages/cnsa2-pki-auditor/) |
| [@pqblocks/pqc-compat-registry](https://github.com/PQBlocks/pqc-compat-registry) | [npm 1.0.0](https://www.npmjs.com/package/@pqblocks/pqc-compat-registry/v/1.0.0) | Look up algorithm identifiers and parameter sizes. | [Guide](https://docs.pqblocks.org/packages/pqc-compat-registry/) |
| [pqblocks-agility](https://github.com/PQBlocks/crypto-agility) | [PyPI 0.1.0](https://pypi.org/project/pqblocks-agility/0.1.0/) | Track cryptographic agility and inventory changes in CI. | [Guide](https://docs.pqblocks.org/packages/agility/) |
| [pqblocks-binary-cbom](https://github.com/PQBlocks/binary-deadline-cbom) | [PyPI 0.1.0](https://pypi.org/project/pqblocks-binary-cbom/0.1.0/) | Build a cryptographic inventory from binary artifacts. | [Guide](https://docs.pqblocks.org/packages/binary-cbom/) |
| [pqblocks-cbom](https://github.com/PQBlocks/cbom-enricher) | [PyPI 0.1.0](https://pypi.org/project/pqblocks-cbom/0.1.0/) | Enrich CycloneDX inventories with cryptographic metadata. | [Guide](https://docs.pqblocks.org/packages/cbom/) |
| [pqblocks-cnsa-evidence](https://github.com/PQBlocks/cnsa-evidence-pack) | [PyPI 0.1.0](https://pypi.org/project/pqblocks-cnsa-evidence/0.1.0/) | Prepare migration evidence from inventories and build lockfiles. | [Guide](https://docs.pqblocks.org/packages/cnsa-evidence/) |
| [pqblocks-crypto-deprecation](https://github.com/PQBlocks/crypto-deprecation) | [PyPI 0.1.0](https://pypi.org/project/pqblocks-crypto-deprecation/0.1.0/) | Look up algorithm transition dates and their cited guidance. | [Guide](https://docs.pqblocks.org/packages/crypto-deprecation/) |
| [pqblocks-jwe-audit](https://github.com/PQBlocks/jwe-policy-auditor) | [PyPI 0.1.0](https://pypi.org/project/pqblocks-jwe-audit/0.1.0/) | Check JWE algorithms and parameters against policy. | [Guide](https://docs.pqblocks.org/packages/jwe-audit/) |
| [pqblocks-lint](https://github.com/PQBlocks/pqc-lint) | [PyPI 0.1.0](https://pypi.org/project/pqblocks-lint/0.1.0/) | Trace selected cryptographic operations in Python source. | [Guide](https://docs.pqblocks.org/packages/lint/) |
| [pqblocks-policy](https://github.com/PQBlocks/crypto-policy-engine) | [PyPI 0.1.0](https://pypi.org/project/pqblocks-policy/0.1.0/) | Evaluate assets and inventories against a policy profile. | [Guide](https://docs.pqblocks.org/packages/policy/) |
| [pqblocks-scan](https://github.com/PQBlocks/cbom-scanner) | [PyPI 0.1.0](https://pypi.org/project/pqblocks-scan/0.1.0/) | Inventory cryptography in source code and produce CBOM and SARIF reports. | [Guide](https://docs.pqblocks.org/packages/scan/) |
| [pqblocks-tls-evidence](https://github.com/PQBlocks/pqblocks-tls-evidence) | [crates.io 0.1.0](https://crates.io/crates/pqblocks-tls-evidence/0.1.0) | Record which key exchange a Rust TLS connection actually negotiated. | [Guide](https://docs.pqblocks.org/packages/rust/tls-evidence/) |

## PQ cryptography

| Package | Snapshot release | Purpose | Docs |
| --- | --- | --- | --- |
| [@pqblocks/post-quantum-verify](https://github.com/PQBlocks/post-quantum-verify) | [npm 0.1.0](https://www.npmjs.com/package/@pqblocks/post-quantum-verify/v/0.1.0) | Verify ML-DSA signatures or require both ML-DSA and Ed25519 on a release. | [Guide](https://docs.pqblocks.org/packages/post-quantum-verify/) |
| [pqblocks-core](https://github.com/PQBlocks/hybrid-sdk) | [PyPI 0.1.0](https://pypi.org/project/pqblocks-core/0.1.0/) | Access the hybrid cryptography SDK and its C libraries. | [Guide](https://docs.pqblocks.org/packages/core/) |
| [pqblocks-ct-verify](https://github.com/PQBlocks/ct-verify) | [PyPI 0.1.0](https://pypi.org/project/pqblocks-ct-verify/0.1.0/) | Work with Certificate Transparency timestamps and ML-DSA. | [Guide](https://docs.pqblocks.org/packages/ct-verify/) |
| [pqblocks-files](https://github.com/PQBlocks/hybrid-file-encryption) | [PyPI 0.1.0](https://pypi.org/project/pqblocks-files/0.1.0/) | Encrypt files using hybrid key establishment and authenticated chunks. | [Guide](https://docs.pqblocks.org/packages/files/) |
| [pqblocks-fips-dualmode](https://github.com/PQBlocks/fips-dualmode) | [PyPI 0.1.0](https://pypi.org/project/pqblocks-fips-dualmode/0.1.0/) | Switch between classical and hybrid cryptographic modes. | [Guide](https://docs.pqblocks.org/packages/fips-dualmode/) |
| [pqblocks-hybrid-cert-validator](https://github.com/PQBlocks/hybrid-cert-validator) | [PyPI 0.1.0](https://pypi.org/project/pqblocks-hybrid-cert-validator/0.1.0/) | Inspect composite signatures in X.509 certificates. | [Guide](https://docs.pqblocks.org/packages/hybrid-cert-validator/) |
| [pqblocks-jose](https://github.com/PQBlocks/hybrid-jose) | [PyPI 0.1.0](https://pypi.org/project/pqblocks-jose/0.1.0/) | Work with hybrid signatures and encryption in JOSE tokens. | [Guide](https://docs.pqblocks.org/packages/jose/) |
| [pqblocks-primitives](https://github.com/PQBlocks/fips-pqc-primitives) | [PyPI 0.1.0](https://pypi.org/project/pqblocks-primitives/0.1.0/) | Use ML-KEM, ML-DSA and SLH-DSA primitives. | [Guide](https://docs.pqblocks.org/packages/primitives/) |
| [pqblocks-qse-sdk](https://github.com/PQBlocks/pqblock-qse-sdk) | [PyPI 0.1.0](https://pypi.org/project/pqblocks-qse-sdk/0.1.0/) | Integrate post-quantum key establishment and signatures. | [Guide](https://docs.pqblocks.org/packages/qse-sdk/) |
| [pqblocks-sigstore-ml-dsa](https://github.com/PQBlocks/sigstore-ml-dsa) | [PyPI 0.1.0](https://pypi.org/project/pqblocks-sigstore-ml-dsa/0.1.0/) | Work with ML-DSA signatures, DSSE envelopes and Rekor records. | [Guide](https://docs.pqblocks.org/packages/sigstore-ml-dsa/) |
| [pqblocks-verify](https://github.com/PQBlocks/pqblocks-verify) | [crates.io 0.1.0](https://crates.io/crates/pqblocks-verify/0.1.0) | Verify pure ML-DSA or require both Ed25519 and ML-DSA on a release manifest. | [Guide](https://docs.pqblocks.org/packages/rust/verify/) |

## Interoperability

| Package | Snapshot release | Purpose | Docs |
| --- | --- | --- | --- |
| [pqblocks-csr-pop](https://github.com/PQBlocks/mlkem-csr-pop) | [PyPI 0.1.0](https://pypi.org/project/pqblocks-csr-pop/0.1.0/) | Build certificate requests with ML-KEM proof of possession. | [Guide](https://docs.pqblocks.org/packages/csr-pop/) |
| [pqblocks-jwe](https://github.com/PQBlocks/hybrid-jwe) | [PyPI 0.1.0](https://pypi.org/project/pqblocks-jwe/0.1.0/) | Encode and parse a hybrid JWE representation. | [Guide](https://docs.pqblocks.org/packages/jwe/) |
| [pqblocks-openpgp](https://github.com/PQBlocks/openpgp) | [PyPI 0.1.0](https://pypi.org/project/pqblocks-openpgp/0.1.0/) | Work with post-quantum OpenPGP messages. | [Guide](https://docs.pqblocks.org/packages/openpgp/) |
| [pqblocks-spki](https://github.com/PQBlocks/pqblocks-spki) | [crates.io 0.1.0](https://crates.io/crates/pqblocks-spki/0.1.0) | Identify the algorithm and intended role of a public key in a certificate. | [Guide](https://docs.pqblocks.org/packages/rust/spki/) |
| [pqblocks-tls](https://github.com/PQBlocks/tls-hybrid-fuzzer) | [PyPI 0.2.0](https://pypi.org/project/pqblocks-tls/0.2.0/) | Test hybrid TLS handshake formats in a controlled development environment. | [Guide](https://docs.pqblocks.org/packages/tls/) |
| [pqblocks-tls-interop](https://github.com/PQBlocks/tls-hybrid-interop) | [PyPI 0.1.0](https://pypi.org/project/pqblocks-tls-interop/0.1.0/) | Inspect hybrid TLS negotiation up to ServerHello. | [Guide](https://docs.pqblocks.org/packages/tls-interop/) |
| [pqblocks-wire](https://github.com/PQBlocks/pqc-wireformat) | [PyPI 0.1.0](https://pypi.org/project/pqblocks-wire/0.1.0/) | Encode and parse PQBlocks length-prefixed cryptographic frames. | [Guide](https://docs.pqblocks.org/packages/wire/) |

## Conformance

| Package | Snapshot release | Purpose | Docs |
| --- | --- | --- | --- |
| [@pqblocks/aq-cbom-ccf](https://github.com/PQBlocks/aq-cbom-ccf) | [npm 0.1.0](https://www.npmjs.com/package/@pqblocks/aq-cbom-ccf/v/0.1.0) | Check a cryptographic bill of materials against the Applied Quantum profile. | [Guide](https://docs.pqblocks.org/packages/aq-cbom-ccf/) |
| [@pqblocks/browser-pqc-verifier](https://github.com/PQBlocks/browser-pqc-verifier) | [npm 0.1.0](https://www.npmjs.com/package/@pqblocks/browser-pqc-verifier/v/0.1.0) | Inspect post-quantum certificates and chains in JavaScript. | [Guide](https://docs.pqblocks.org/packages/browser-pqc-verifier/) |
| [@pqblocks/pqc-acvp-runner](https://github.com/PQBlocks/pqc-acvp-runner) | [npm 1.0.0](https://www.npmjs.com/package/@pqblocks/pqc-acvp-runner/v/1.0.0) | Run ML-KEM and ML-DSA test vectors in Node.js. | [Guide](https://docs.pqblocks.org/packages/pqc-acvp-runner/) |
| [pqblocks-acvp](https://github.com/PQBlocks/acvp-conformance) | [PyPI 0.1.0](https://pypi.org/project/pqblocks-acvp/0.1.0/) | Compare ML-KEM and ML-DSA results across implementations using ACVP vectors. | [Guide](https://docs.pqblocks.org/packages/acvp/) |
| [pqblocks-cbom-ccf](https://github.com/PQBlocks/cbom-ccf) | [PyPI 0.1.0](https://pypi.org/project/pqblocks-cbom-ccf/0.1.0/) | Check CycloneDX cryptographic inventory conformance. | [Guide](https://docs.pqblocks.org/packages/cbom-ccf/) |
| [pqblocks-fips-check](https://github.com/PQBlocks/fips-boundary-validator) | [PyPI 0.1.0](https://pypi.org/project/pqblocks-fips-check/0.1.0/) | Check ML-KEM and ML-DSA boundary conditions and hybrid key exchange. | [Guide](https://docs.pqblocks.org/packages/fips-check/) |

## Quantum-inspired

| Package | Snapshot release | Purpose | Docs |
| --- | --- | --- | --- |
| [pqblocks-anneal-sa](https://github.com/PQBlocks/simulated-annealing) | [PyPI 0.1.0](https://pypi.org/project/pqblocks-anneal-sa/0.1.0/) | Run a classical simulated annealing baseline. | [Guide](https://docs.pqblocks.org/packages/anneal-sa/) |
| [pqblocks-anneal-schedule](https://github.com/PQBlocks/annealing-schedule) | [PyPI 0.1.0](https://pypi.org/project/pqblocks-anneal-schedule/0.1.0/) | Construct annealing schedules from instance statistics. | [Guide](https://docs.pqblocks.org/packages/anneal-schedule/) |
| [pqblocks-anneal-sqa](https://github.com/PQBlocks/simulated-quantum-annealing) | [PyPI 0.1.0](https://pypi.org/project/pqblocks-anneal-sqa/0.1.0/) | Simulate quantum annealing using a classical Monte Carlo method. | [Guide](https://docs.pqblocks.org/packages/anneal-sqa/) |
| [pqblocks-bifurcation](https://github.com/PQBlocks/simulated-bifurcation) | [PyPI 0.1.0](https://pypi.org/project/pqblocks-bifurcation/0.1.0/) | Explore ballistic and discrete simulated bifurcation. | [Guide](https://docs.pqblocks.org/packages/bifurcation/) |
| [pqblocks-digital-anneal](https://github.com/PQBlocks/digital-annealing) | [PyPI 0.1.0](https://pypi.org/project/pqblocks-digital-anneal/0.1.0/) | Explore a parallel-trial heuristic for Ising and QUBO problems. | [Guide](https://docs.pqblocks.org/packages/digital-anneal/) |
| [pqblocks-population-anneal](https://github.com/PQBlocks/population-annealing) | [PyPI 0.1.0](https://pypi.org/project/pqblocks-population-anneal/0.1.0/) | Explore population annealing for Ising and QUBO models. | [Guide](https://docs.pqblocks.org/packages/population-anneal/) |
| [pqblocks-qiea](https://github.com/PQBlocks/quantum-inspired-evolutionary) | [PyPI 0.1.0](https://pypi.org/project/pqblocks-qiea/0.1.0/) | Model an evolutionary search using simulated quantum bits. | [Guide](https://docs.pqblocks.org/packages/qiea/) |
| [pqblocks-qubo](https://github.com/PQBlocks/qubo-core) | [PyPI 0.1.0](https://pypi.org/project/pqblocks-qubo/0.1.0/) | Build and convert binary quadratic optimisation models. | [Guide](https://docs.pqblocks.org/packages/qubo/) |
| [pqblocks-qubo-bench](https://github.com/PQBlocks/qubo-benchmark-harness) | [PyPI 0.1.0](https://pypi.org/project/pqblocks-qubo-bench/0.1.0/) | Compare optimisation runs against reference results. | [Guide](https://docs.pqblocks.org/packages/qubo-bench/) |
| [pqblocks-sparse-bifurcation](https://github.com/PQBlocks/sparse-bifurcation) | [PyPI 0.1.0](https://pypi.org/project/pqblocks-sparse-bifurcation/0.1.0/) | Solve sparse Ising and QUBO instances using discrete bifurcation. | [Guide](https://docs.pqblocks.org/packages/sparse-bifurcation/) |

## Use the data

![Each indexed package links to source code, a release and documentation.](workflow.svg)

[packages.json](packages.json) contains the distribution name, version, ecosystem, task area, description and links for every row. Pin a commit for reproducible use. To list npm packages from a local checkout, run the following command.

```sh
python3 -c 'import json; print([p["name"] for p in json.load(open("packages.json"))["packages"] if p["ecosystem"] == "npm"])'
```

Scope covers all distributions in the [pinned PQBlocks catalog](https://github.com/PQBlocks/pqblocks.github.io/blob/3d0a943eb50d5a87bb70b8adddcf119cdf0764d5/docs/catalog.json). Versions identify a release at the snapshot date. Packages have separate repositories, requirements and support policies. Inclusion says nothing about independent audit, certification or suitability for a particular deployment.

[Apache-2.0](LICENSE) · [Security reporting](https://github.com/PQBlocks/.github/blob/main/SECURITY.md)
