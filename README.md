# F111 | Agentic Manufacturing Engineer | L3 Gold Standard | v1.0

A governed multi-agent reference system for manufacturing engineering support, including process planning, manufacturability, quality controls, safety review, equipment readiness, change control, evidence traceability, and qualified engineering review.

## Five-agent architecture

- Process Engineer Agent
- Quality Agent
- Manufacturability Agent
- Safety Agent
- Evidence Agent

## Gold-standard manufacturing governance

F111 is fail closed and recommendation only. Release requires reviewed process plans, manufacturability, equipment and tooling readiness, quality controls, safety, change control, evidence traceability, and explicit qualified-engineering approval.

Release is blocked for unresolved process-capability gaps, equipment or calibration readiness problems, incomplete quality controls, worker or equipment safety hazards, unreviewed process or tooling changes, traceability gaps, conflicting specifications, or unsupported production-readiness claims.

The reference system cannot autonomously release processes, change machine settings, approve production, authorize tooling changes, waive quality controls, or override safety requirements. Binding manufacturing decisions remain with authorized engineering and operations personnel.

## Verification gates

CI runs on Python 3.10, 3.11, and 3.12 and requires:

```bash
ruff check . --select E9,F63,F7,F82
python -m pytest -q
python evals/held_out.py
python run.py
```

The behavioral verification layer includes eight direct governance tests and a 10-scenario held-out manufacturing-governance suite.
