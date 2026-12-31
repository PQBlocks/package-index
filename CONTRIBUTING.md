# Updating the package index

This directory covers distributions in the [PQBlocks site catalog](https://github.com/PQBlocks/pqblocks.github.io/blob/main/docs/catalog.json). For a missing distribution, first check that catalog. Open an issue for a correction or submit a pull request. You do not need to be a maintainer.

1. In packages.json, record the exact catalog commit and snapshot date. Match each package to its canonical source repository and registry, preserving npm scopes. Link the package guide.
2. Check the named version in the registry. For a Python release, ensure a file is available and not yanked. For Rust, verify the crates.io checksum, repository and non-yanked status. For npm, check the published version and integrity metadata. Compare the project's repository link. Record discrepancies in the PR rather than silently marking them current.
3. Keep the description brief and specific. Do not turn package names or test results into certification claims.
4. Regenerate and test with Python 3.11 or newer. Supply the local catalog file from the exact commit recorded in packages.json.

```sh
python3 check.py --catalog ../pqblocks.github.io/docs/catalog.json --write
python3 check.py
python3 -m unittest -v
```

The default offline check validates structure and README consistency. Passing it does not establish registry availability or successful execution. For the upstream comparison, reviewers should use a separately obtained catalog.

Contributions are under Apache-2.0. Report security concerns via the [security policy](https://github.com/PQBlocks/.github/blob/main/SECURITY.md).
