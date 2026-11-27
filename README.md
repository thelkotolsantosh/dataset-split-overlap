# Dataset Split Overlap

Audit a train/test manifest before measuring model performance. If sessions from the same device appear in training and evaluation, the test may measure familiarity with that device. This tool identifies the affected entities, their row counts and the partitions they connect.

## Run locally

Download the repository and open its directory in Python 3.10 or newer. All dependencies ship with Python.

```sh
python audit.py examples/sessions.csv
python -m unittest discover -s tests -v
```

The example contains four devices and six sessions. Device A occurs twice in train and once in test, so three rows are affected and the train/test pair shares one entity.

## Manifest and output

Create a UTF-8 CSV with the header entity,split and one row per example. Choose a stable grouping key appropriate to the evaluation question. Split names are arbitrary and case-sensitive. Outer whitespace is stripped. A header-only file produces an empty report.

audit.py groups the manifest by entity, counts occurrences per split and counts each shared entity once per partition pair. It prints sorted JSON. Add --fail-on-overlap in a pipeline to return status 1 on findings. Invalid input returns 2; a successful report otherwise returns 0.

## Scope

The audit compares exact IDs. It cannot detect similar text, future information or shared identities represented by different keys. Aggregates are held in memory. Use opaque identifiers because the output lists shared keys. Future work could add a disk-backed store for large manifests.

examples/ holds synthetic sessions and tests/ holds regression checks. See faq.md for interpretation, CONTRIBUTING.md for change guidelines and LICENSE for MIT terms.
