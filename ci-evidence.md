# CI evidence

Workflows:

- generate-evidence (.github/workflows/evidence.yml), manual dispatch: runs harness, clean-copy rerun with cmp, upstream pin check, generates MANIFEST.sha256, records a tamper check in logs/tamper.log, regenerates the final manifest including logs/tamper.log, and commits logs plus MANIFEST.sha256.
- verify-evidence (.github/workflows/verify.yml), push and manual dispatch: if MANIFEST.sha256 exists, reruns harness byte-identically, checks sha256sum -c MANIFEST.sha256, and runs the upstream pin check.
- tamper-abort-expected-failure (.github/workflows/tamper.yml), manual dispatch only: appends a tamper line to harness.py then runs sha256sum -c MANIFEST.sha256; this run is EXPECTED TO FAIL.

Hosted run status is recorded by the Actions tab run permalinks; no run is claimed here before it happens.
