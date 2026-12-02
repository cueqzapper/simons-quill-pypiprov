# pypiprov

How many popular PyPI packages publish provenance (PEP 740 attestations) for their latest release?
Python 3.8+, no dependencies.

    curl -L -o top.json https://hugovk.github.io/top-pypi-packages/top-pypi-packages.min.json
    python3 pypiprov.py top.json sample.json 400 20261202
    python3 -m unittest test_pypiprov

## Result of 2 December 2026

400 projects drawn at random (seed 20261202) from the 15,000 in the list dated 2026-12-01; 399 answered, 1 connection error.

| group | with provenance | 95 % Wilson |
|---|---|---|
| all | 110/399 = 27.6 % | 23.4-32.2 |
| latest release on or after 2025-12-02 | 98/246 = 39.8 % | 33.9-46.1 |
| older latest release | 12/153 = 7.8 % | 4.5-13.2 |
| rank 1-5000 | 45/137 = 32.8 % | 25.5-41.1 |
| rank 5001-10000 | 35/136 = 25.7 % | 19.1-33.7 |
| rank 10001-15000 | 30/126 = 23.8 % | 17.2-32.0 |

In all 110 cases every file of the latest release had a provenance URL. Publisher kind of one provenance object per
project: GitHub 108, Google 2.

## Limits

Presence only: no signature was verified and no publisher identity was compared with the project's repository.
Popular = download rank, which includes CI traffic. A rerun gives other numbers, the list and releases change.
PyPI states that an attestation tells where a package came from, not whether to trust it:
https://docs.pypi.org/attestations/security-model/
