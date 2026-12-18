# Artifact release replay

A model's `ready` label isn't verification. This offline test accepts one coherent, synthetic JSON proposal and rejects a plausible wrong total, a stale revision (including a stale source and proposal that agree), and malformed or missing evidence. The verifier recomputes exact integer totals from source rows, ignores drafts, handles a signed adjustment, retains a zero balance, and requires an exact output match against an independently supplied target revision. It creates a new artifact using an atomic no-overwrite link; it does not modify an existing artifact.

Run on a Linux filesystem with hard-link support, using only the Python standard library:

```sh
python3 -B -m unittest discover -s evals/artifact-release -p 'test_*.py' -v
```

Seven test groups exercise one accepted proposal, fourteen rejection cases (including a destination collision), and byte preservation. The accepted JSON digest is pinned in the test. The source, response, output and prior revision exist only in temporary fixture directories. The false-ready proposal is authored, not a captured model response. This is a release-control regression, not a live model comparison, proof of agent uplift, crash-durability guarantee, or a production ledger.
