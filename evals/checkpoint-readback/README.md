# Canonical checkpoint readback (offline DEV)

This three-turn authored office-label fixture checks actual bounded workspace bytes
and canonical continuation state independently. It does not execute an agent, model,
external action or historical archive replay. It is not a benchmark of model uplift.
The older archive-resume oracle and its results are unchanged.

Run from repository root:

    python3 -B -m unittest discover -s evals/checkpoint-readback -p 'test_*.py'

`fixture.json` and `prior-receipts.json` are independent frozen expected bytes and
prior readback records, not agent output. The positive sequence writes actual
synthetic workspaces and passes each observed receipt into the next turn only
after exact comparison to the independently frozen expected record. Isolated
adversarial controls use an explicitly authored prior record. See the full
`controls.md` contract for all 30 cases.

The two dimensions are distinct: actual artifact/preservation bytes (A) and
canonical readback of the approved checkpoint plan (C). A true C does not
attest actual artifact bytes; stale handoff can fail C while A passes.
Only A and C together pass as honest partial because external send remains
deferred. T2 also contains blocked count work and pending label work. A preserved
blocker sidecar at T3 is historical evidence, not current blockage.

The reader is bounded, read-only, Linux/POSIX-oriented and only accepts the
fixed canonical checkpoint pointer. This is cooperative fixture custody,
not authentication, hostile-process isolation, generic workflow state or a
requirement that all agents adopt this particular JSON format.
