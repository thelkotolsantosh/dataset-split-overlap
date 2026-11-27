## 1. What does this utility audit?

It compares entity membership across dataset partitions.

## 2. Why group by entity?

Repeated observations of a device can appear in training and test sets even when individual session IDs differ.

## 3. When should I run it?

Run after generating splits and before training or reporting evaluation metrics.

## 4. What findings are available?

The report lists shared entities, per-split frequencies, affected rows and pairwise overlap.

## 5. Which language is used?

Python implements the reader, grouping logic and CLI.

## 6. What dependencies are needed?

The implementation uses only the Python standard library.

## 7. What machine can run it?

Any machine with Python 3.10 or later and memory for the distinct entity and split combinations.

## 8. How do I install it?

Download the repository, open its directory and run audit.py with Python.

## 9. How do I enable pipeline gating?

Pass --fail-on-overlap to exit with status 1 when an entity spans partitions.

## 10. How do I run the demonstration?

Run python audit.py examples/sessions.csv from the repository root.

## 11. Where is the core algorithm?

The audit function in audit.py accepts a text stream and returns a dictionary.

## 12. How are three-way overlaps counted?

One shared entity in three partitions contributes once to each of the three pairs.

## 13. What does one input row represent?

One dataset example and its grouping key and partition assignment.

## 14. What is an affected row?

Any occurrence of an entity that appears in two or more splits.

## 15. Can I use custom partition names?

Yes. Values such as fold-1 and fold-2 work without configuration.

## 16. How are malformed records handled?

Missing fields, blank values and wrong column counts stop the command with status 2.

## 17. Does repeated training data always count as overlap?

Multiple occurrences within one split alone contribute zero affected rows.

## 18. Why did an expected match disappear?

Check case and the identifier mapping across source systems. Only exact trimmed keys match.

## 19. How are tests executed?

Use python -m unittest discover -s tests -v from the project root.

## 20. How do I propose a change?

Include a small manifest showing the intended behavior and a regression test.

## 21. Can it find duplicate images?

Only when you provide a common key such as a content digest. The tool does not inspect images.

## 22. Can it guard an evaluation pipeline?

Use the optional exit status and choose an entity definition aligned with the intended generalization target.

## 23. How might larger manifests be handled?

A future disk-backed grouping stage could limit memory growth.

## 24. What information is exposed in output?

Shared entity identifiers are printed. Use opaque IDs and protect exported reports.

## 25. Where can I see an explained result?

The README interprets device-A in the six-session example.

