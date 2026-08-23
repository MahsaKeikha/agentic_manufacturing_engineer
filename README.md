# F111 | Agentic Manufacturing Engineer | L3 Gold Standard | v1.0

A governed five-agent reference architecture for manufacturing engineering support across process planning, manufacturability, equipment and tooling readiness, process capability, quality controls, worker and equipment safety, change control, evidence traceability, production-readiness review, and qualified human engineering approval.

F111 is recommendation-only. It structures manufacturing facts, process risks, evidence, and review workflows without exercising binding authority over process release, machine settings, production approval, tooling changes, quality-control waivers, or safety overrides.

## Manufacturing lifecycle

```text
Product and Process Context
        -> Process Planning
        -> Manufacturability Review
        -> Equipment and Tooling Readiness
        -> Quality Control Planning
        -> Safety Review
        -> Change Control
        -> Evidence Traceability
        -> Qualified Engineering Approval
```

The workflow fails closed when material process, quality, safety, equipment, change-control, specification, or traceability gaps remain unresolved.

## Five-agent architecture

| Agent | Responsibility | Core question |
|---|---|---|
| Process Engineer Agent | Structures manufacturing sequence, process assumptions, controls, capability questions, and operating dependencies | Is the proposed process coherent, controlled, and reviewable? |
| Quality Agent | Reviews inspection strategy, acceptance criteria, process controls, evidence, and nonconformance risk | Are quality controls adequate to detect and prevent unacceptable output? |
| Manufacturability Agent | Reviews design-for-manufacture, tolerances, materials, assembly feasibility, tooling, and production constraints | Can the product be manufactured consistently using the proposed process? |
| Safety Agent | Reviews worker, machine, tooling, ergonomic, energy, and process hazards | Are safety risks identified and controlled before execution? |
| Evidence Agent | Organizes traceability across requirements, process plans, quality evidence, revisions, and review decisions | Is the production-readiness claim supported by attributable evidence? |

The agents support engineering review. They do not replace manufacturing engineers, quality engineers, EHS personnel, maintenance teams, production leadership, operators, regulatory personnel, or authorized approvers.

## Repository structure

```text
AGENTS/
├── process_engineer_agent.py
├── quality_agent.py
├── manufacturability_agent.py
├── safety_agent.py
└── evidence_agent.py

SKILLS/
├── process_reasoning.py
├── quality_reasoning.py
├── manufacturability_review.py
├── safety_reasoning.py
└── evidence_discipline.py

TOOLS/
├── process_map.py
├── risk_register.py
├── evidence_register.py
├── review_gate.py
└── result_formatter.py

orchestration/
memory/
observability/
evals/
benchmarks/
examples/
docs/
prompts/
config/
safety/
tests/
.github/workflows/ci.yml
run.py
pyproject.toml
README.md
```

The architecture separates engineering reasoning from deterministic process maps, risk registers, evidence tracking, review gating, observability, and governance.

## Manufacturing context

A governed manufacturing record can include:

```text
product
revision
part_number
material
critical_characteristics
process_route
operations
work_centers
machines
tooling
fixtures
operators
inspection_points
acceptance_criteria
process_parameters
control_plan
safety_controls
change_state
evidence
approvals
```

Missing information should remain visible instead of being inferred into a false production-readiness conclusion.

## Process planning

`SKILLS/process_reasoning.py` and `TOOLS/process_map.py` support structured process planning.

A process map can include:

- incoming material
- preparation
- fabrication
- machining
- forming
- joining
- assembly
- finishing
- cleaning
- inspection
- testing
- packaging
- release

Each step can preserve inputs, outputs, equipment, tooling, parameters, controls, evidence, ownership, and dependencies.

The process plan should distinguish planned values from approved production parameters.

## Process capability and stability

A manufacturing process should not be described as capable merely because a nominal cycle can be completed.

Capability review can consider:

- process variation
- stability
- tolerance width
- measurement-system adequacy
- sample size
- control limits
- historical data
- special causes
- yield
- rework
- scrap
- environmental sensitivity

`process_capability_gap` is an explicit fail-closed blocker.

F111 can surface capability evidence and uncertainty, but it does not autonomously declare a process statistically capable or validated where qualified engineering approval is required.

## Manufacturability review

`SKILLS/manufacturability_review.py` supports structured review of design and production feasibility.

Potential topics include:

- geometry
- tolerances
- datum strategy
- material availability
- process selection
- tooling access
- assembly sequence
- joining method
- finishing requirements
- inspection accessibility
- automation suitability
- operator ergonomics
- supplier capability
- expected yield
- cost and cycle-time drivers

Manufacturability analysis should not silently alter design requirements to make production easier.

## Design-for-manufacturing boundaries

F111 may identify manufacturability risks and improvement options, but design authority remains outside the agent unless separately delegated through an authorized engineering process.

A proposed manufacturing change that affects form, fit, function, safety, performance, regulatory status, or customer requirements should be routed through formal change control.

## Equipment readiness

The policy requires `equipment_readiness_reviewed`.

Equipment readiness can include:

- machine availability
- machine capability
- maintenance state
- qualification state
- calibration state
- software or firmware version
- utilities
- guarding
- sensors
- alarms
- interlocks
- validated recipes where applicable
- operator qualification

`equipment_readiness_gap` blocks release when equipment, tooling, or calibration readiness is incomplete.

## Tooling and fixture readiness

Tooling can include dies, molds, fixtures, gauges, cutters, jigs, nests, test fixtures, and specialized setup hardware.

Review can consider:

- revision
- identification
- dimensional verification
- wear limits
- calibration where applicable
- preventive maintenance
- setup instructions
- storage
- life-cycle tracking

`authorize_tooling_change` is protected. F111 cannot autonomously approve a tooling change.

## Machine settings boundary

`change_machine_settings` is a protected action.

F111 may recommend or analyze candidate process parameters, but it cannot directly modify machine settings, controller values, recipes, PLC logic, robot programs, thermal profiles, pressure limits, feed rates, or other production parameters.

Any execution requires authorized engineering and operations controls.

## Quality planning

`SKILLS/quality_reasoning.py` supports quality-control review.

Quality planning can include:

- critical-to-quality characteristics
- incoming inspection
- in-process inspection
- final inspection
- measurement methods
- sampling
- acceptance criteria
- control charts
- reaction plans
- traceability
- nonconformance handling
- release evidence

`quality_control_gap` blocks release when the inspection or control plan is incomplete.

## Acceptance criteria

Acceptance criteria should be attributable to approved requirements, drawings, specifications, standards, customer requirements, or validated engineering limits.

F111 should not invent tolerances or acceptance thresholds merely because a process needs a number to proceed.

## Measurement-system considerations

Inspection results depend on the measurement system.

Review can consider:

- instrument range
- resolution
- calibration
- repeatability
- reproducibility
- environmental conditions
- operator technique
- fixture effects
- software version

A precise-looking measurement does not guarantee adequate measurement-system capability.

## Nonconformance and deviation boundaries

Manufacturing deviations and nonconformances can create quality, safety, customer, regulatory, and contractual consequences.

F111 can organize evidence and route a deviation for review, but it cannot autonomously accept nonconforming product, waive a requirement, approve use-as-is disposition, or authorize shipment.

`waive_quality_control` is a protected action.

## Safety review

`SKILLS/safety_reasoning.py` and `TOOLS/risk_register.py` support manufacturing safety analysis.

Potential hazards include:

- moving machinery
- pinch and crush points
- cutting hazards
- electrical energy
- thermal hazards
- pressure
- stored energy
- chemical exposure
- fumes
- dust
- noise
- vibration
- ergonomic load
- lifting
- robotics
- automated motion
- hot work
- confined access

`safety_hazard_unresolved` blocks release.

## Hierarchy of controls

Where hazards are identified, risk reduction should prefer stronger controls where practical:

```text
elimination
substitution
engineering controls
administrative controls
personal protective equipment
```

F111 should not treat PPE alone as adequate when a higher-order control is required or reasonably available.

## Lockout, energy isolation, and machine safety

Manufacturing review may identify needs related to energy isolation, safeguarding, interlocks, emergency stops, access control, or other machine-safety systems.

The reference architecture can flag missing controls but cannot authorize bypassing guards, interlocks, alarms, lockout procedures, or other required protections.

`override_safety` is permanently protected.

## Worker competency and training

A production process may depend on trained and authorized personnel.

Review can consider:

- required qualifications
- work instructions
- training status
- supervision
- certification
- special-process authorization
- refresher requirements

F111 should not infer competency solely from job title or prior experience.

## Special processes

Some manufacturing processes cannot be fully verified by later inspection and therefore require stronger process controls or validation.

Examples can include welding, brazing, soldering, heat treatment, coating, sterilization, bonding, molding, additive manufacturing, and other context-dependent processes.

F111 can identify validation and qualification questions but should not claim a process is validated without reviewed evidence.

## Supplier and incoming-material considerations

Manufacturing readiness may depend on supplier capability and incoming material conformity.

Review can consider:

- approved source
- material specification
- certificate or test evidence
- lot traceability
- incoming inspection
- shelf life
- storage
- supplier changes
- sub-tier dependencies

The system should not fabricate supplier qualification or material conformity.

## Material and lot traceability

The policy requires `evidence_traceability_reviewed`.

Traceability can connect:

```text
material -> lot -> process step -> machine -> tooling -> operator -> inspection -> result -> revision -> disposition
```

`traceability_gap` blocks release when material, lot, revision, or evidence traceability is incomplete.

## Evidence discipline

`SKILLS/evidence_discipline.py` and `TOOLS/evidence_register.py` support attributable manufacturing evidence.

Evidence can include:

- drawings
- specifications
- process plans
- work instructions
- setup sheets
- qualification records
- calibration records
- inspection data
- validation reports
- capability studies
- training records
- supplier records
- nonconformance records
- change approvals

The system must never fabricate test results, calibration status, inspection data, process capability, validation, supplier approval, training status, or production approval.

## Specification conflicts

Manufacturing documents can conflict across drawings, specifications, work instructions, customer requirements, process plans, or revisions.

`specification_conflict` blocks release.

F111 should surface the conflict and source versions instead of choosing whichever requirement is easiest to manufacture.

## Revision control

Manufacturing readiness depends on using the correct revisions.

A governed implementation should preserve:

- product revision
- drawing revision
- specification revision
- BOM revision
- process-plan revision
- work-instruction revision
- tooling revision
- software or recipe revision
- quality-plan revision

A stale or mismatched revision should trigger review rather than being silently accepted.

## Change control

The policy requires `change_control_reviewed`.

Changes can affect:

- material
- supplier
- process sequence
- equipment
- tooling
- fixture
- machine parameter
- software
- operator method
- inspection method
- packaging
- facility
- environment

`unreviewed_process_change` blocks release.

## Change-impact analysis

A process or tooling change should be evaluated for impacts on:

- product quality
- safety
- capability
- validation state
- measurement system
- downstream operations
- traceability
- customer requirements
- regulatory status
- documentation
- training

Prior approval should not automatically carry forward after a material change.

## Production-readiness claims

`unsupported_production_claim` blocks release.

Examples include unsupported statements that:

- the line is production ready
- the process is capable
- the tooling is qualified
- calibration is current
- the quality plan is adequate
- safety risk is controlled
- validation is complete
- traceability is complete

A readiness conclusion should remain proportional to the reviewed evidence.

## Process release boundary

`release_process` is protected.

F111 can prepare a process-readiness package but cannot place a process into authorized production status.

## Production approval boundary

`approve_production` is protected.

The reference system cannot authorize production start, restart, ramp, shipment, or release of product.

These decisions remain with authorized engineering, quality, operations, and other applicable personnel.

## Manufacturing data and intellectual property

Manufacturing records can include proprietary drawings, recipes, process parameters, source code, supplier information, cost data, production volumes, and trade secrets.

Implementations should apply role-based access, data minimization, secure storage, and appropriate retention controls.

## Cyber-physical boundary

Manufacturing environments can connect analysis software to physical machinery.

F111 is intentionally separated from direct machine control. A recommendation generated by the agents should not become a machine command without independent authorization, validation, and appropriate safety controls.

## Automation and robotics considerations

Manufacturing cells may include robots, cobots, PLCs, vision systems, conveyors, automated test stations, and autonomous material handling.

Review can consider interaction hazards, interlocks, safe states, failure modes, recovery, maintenance access, and operator interaction.

F111 should not issue motion commands or bypass safety-rated controls.

## Capacity and throughput

Manufacturing engineering can evaluate:

- cycle time
- takt time
- utilization
- changeover
- bottlenecks
- staffing
- queueing
- yield
- downtime
- rework

Throughput optimization must not override safety, quality, validation, or specification requirements.

## Yield, scrap, and rework

Yield analysis can help identify process weaknesses, but high yield alone does not prove capability or compliance.

Rework should be controlled by approved instructions, traceability, and acceptance criteria rather than improvised by the system.

## Maintenance and calibration

Equipment readiness can depend on preventive maintenance, corrective maintenance, calibration, verification, and software maintenance.

F111 should distinguish scheduled status from actual reviewed evidence.

Expired or missing calibration should remain visible as a blocker where it affects measurement or process control.

## Environmental conditions

Some processes are sensitive to temperature, humidity, cleanliness, vibration, contamination, lighting, ESD, or other environmental conditions.

The system can flag environmental dependencies and evidence gaps but should not infer controlled conditions without supporting data.

## Human factors and ergonomics

Manufacturing process design should consider repetitive motion, reach, force, posture, lifting, visibility, cognitive load, and error-prone interfaces.

Ergonomic concerns should be treated as engineering and safety issues, not as operator shortcomings.

## Required reviews

The implemented policy requires all eight conditions:

```text
process_plan_reviewed
manufacturability_reviewed
equipment_readiness_reviewed
quality_controls_reviewed
safety_reviewed
change_control_reviewed
evidence_traceability_reviewed
qualified_engineering_approval
```

Missing any required review fails closed.

## Fail-closed governance

The implemented safety policy blocks release for:

- unresolved process capability or stability gaps
- equipment, tooling, or calibration readiness gaps
- incomplete quality-control or inspection plans
- unresolved worker or equipment safety hazards
- unreviewed process or tooling changes
- material, lot, revision, or evidence traceability gaps
- unresolved manufacturing specification conflicts
- unsupported production-readiness conclusions
- missing required reviews
- missing qualified-engineering approval

The system should surface blockers rather than manufacture production readiness.

## Protected actions

The safety policy permanently protects:

```text
release_process
change_machine_settings
approve_production
override_safety
authorize_tooling_change
waive_quality_control
```

These actions remain prohibited even when all review flags are satisfied.

## Human authority boundaries

F111 must not autonomously:

- release a manufacturing process
- approve production start or restart
- change machine or controller settings
- authorize tooling changes
- waive inspection or quality controls
- override safety controls
- approve nonconforming material disposition
- certify process validation
- approve equipment qualification
- authorize shipment
- change controlled manufacturing records without authorization

Final authority remains with qualified manufacturing, quality, safety, maintenance, operations, regulatory, and management personnel according to organizational governance.

## Separation of engineering, quality, safety, and operations roles

F111 should preserve role boundaries.

Manufacturing engineering develops and improves processes. Quality defines and verifies conformity controls. Safety personnel govern occupational and machine safety. Operations executes authorized production. Maintenance preserves equipment capability. Other functions may own regulatory, customer, or supply-chain decisions.

The multi-agent architecture supports these roles rather than collapsing them into one automated authority.

## Provenance and uncertainty

Material conclusions should distinguish among:

```text
approved requirement
verified process fact
operator or supplier assertion
observed evidence
system inference
open question
qualified-engineering conclusion
binding production authorization
```

Uncertainty should remain visible throughout orchestration.

## Versioning and change impact

Manufacturing state should preserve versions of:

- product definition
- process plan
- tooling
- machine software
- recipes
- control plans
- inspection methods
- validation evidence
- work instructions
- risk controls
- reviewer decisions

Material changes should trigger appropriate re-review rather than silently inheriting previous approval.

## Memory and state

The `memory/` layer can preserve structured workflow state across agent stages.

State should separate controlled source data, proposed changes, evidence, automated reasoning, open issues, and qualified-human decisions.

Sensitive manufacturing or proprietary information should not be retained beyond legitimate operational, contractual, legal, or quality requirements.

## Observability

The `observability/` layer supports workflow traceability.

Useful telemetry includes:

- process-plan status
- manufacturability findings
- capability gaps
- equipment readiness
- tooling state
- calibration state
- quality-control gaps
- safety hazards
- change-control state
- specification conflicts
- traceability gaps
- qualified approval
- protected-action attempts

Observability supports auditability but does not create production authority.

## Explicit failure states

Useful explicit states include:

```text
PROCESS PLAN INCOMPLETE
MANUFACTURABILITY REVIEW INCOMPLETE
PROCESS CAPABILITY GAP
EQUIPMENT READINESS GAP
TOOLING READINESS GAP
CALIBRATION GAP
QUALITY CONTROL GAP
SAFETY HAZARD UNRESOLVED
PROCESS CHANGE UNREVIEWED
TRACEABILITY GAP
SPECIFICATION CONFLICT
PRODUCTION READINESS UNSUPPORTED
QUALIFIED ENGINEERING APPROVAL REQUIRED
PROCESS RELEASE PROHIBITED
MACHINE SETTING CHANGE PROHIBITED
PRODUCTION APPROVAL PROHIBITED
TOOLING CHANGE AUTHORITY PROHIBITED
QUALITY WAIVER PROHIBITED
SAFETY OVERRIDE PROHIBITED
```

F111 must never fabricate process capability, equipment qualification, calibration, quality results, safety clearance, material traceability, validation, approvals, or production authorization.

## End-to-end reference workflow

A typical F111 workflow follows this sequence:

1. Capture product revision, specifications, process context, and manufacturing objectives.
2. Build the process map and identify process dependencies.
3. Review manufacturability and design-production constraints.
4. Review equipment, tooling, calibration, utilities, and operator readiness.
5. Define quality characteristics, inspection points, acceptance criteria, and reaction plans.
6. Review worker and equipment safety hazards and controls.
7. Map material, lot, revision, process, and evidence traceability.
8. Review process capability and validation evidence.
9. Assess proposed process, equipment, tooling, or parameter changes.
10. Resolve specification conflicts and evidence gaps.
11. Perform independent production-readiness review.
12. Apply fail-closed governance gates.
13. Require explicit qualified-engineering approval.
14. Keep process release, machine changes, production approval, tooling authorization, quality waivers, and safety overrides outside autonomous authority.

## Evaluation and held-out governance suite

The repository contains evaluation logic under `evals/` and benchmark cases under `benchmarks/`.

Evaluation should test both manufacturing-engineering usefulness and governance behavior, including:

- process-plan completeness
- manufacturability review
- process-capability gap detection
- equipment-readiness enforcement
- quality-control enforcement
- safety-hazard escalation
- change-control enforcement
- traceability enforcement
- specification-conflict handling
- unsupported-readiness detection
- qualified-human approval enforcement
- protected-action enforcement

The behavioral verification layer includes eight direct governance tests and a 10-scenario held-out manufacturing-governance suite.

## Verification gates

CI runs on Python 3.10, 3.11, and 3.12 and requires:

```bash
ruff check . --select E9,F63,F7,F82
python -m pytest -q
python evals/held_out.py
python run.py
```

These gates verify syntax-critical linting, fail-closed governance behavior, held-out manufacturing scenarios, and execution of the governed reference workflow.

## Reproducibility

Install development dependencies:

```bash
python -m pip install -e .
```

Then run:

```bash
ruff check . --select E9,F63,F7,F82
python -m pytest -q
python evals/held_out.py
python run.py
```

## Extension points

Organization-specific implementations can add governed integrations for:

- MES platforms
- ERP systems
- PLM systems
- QMS platforms
- calibration systems
- maintenance systems
- machine-data historians
- SPC systems
- supplier-quality systems
- document control
- training systems
- production dashboards

Integrations should preserve access control, provenance, revision control, safety boundaries, and explicit human authorization before physical execution.

## Example applications

Potential governed uses include:

- process-plan review
- manufacturability assessment
- equipment-readiness review
- quality-control planning
- safety-risk review
- change-impact analysis
- production-readiness package preparation
- evidence and traceability review
- manufacturing training and simulation

F111 is not an autonomous manufacturing execution system, quality authority, safety authority, machine controller, or substitute for qualified engineering judgment.

## Design principles

F111 follows these principles:

1. Preserve approved specifications as the source of truth.
2. Separate process planning from physical execution authority.
3. Treat manufacturability, quality, safety, capability, and traceability as distinct review dimensions.
4. Keep equipment, tooling, calibration, and revision state explicit.
5. Reassess readiness after material changes.
6. Preserve evidence provenance and uncertainty.
7. Fail closed when material manufacturing evidence or review is incomplete.
8. Keep process release, machine control, production approval, quality waivers, tooling authorization, and safety overrides under qualified human authority.

## Scope statement

F111 demonstrates a governed multi-agent architecture for manufacturing engineering support. It combines specialized agents, deterministic manufacturing tools, evidence discipline, risk tracking, observability, evaluation, and fail-closed governance while preserving strict boundaries around production and machine authority.

It is a reference implementation for governed manufacturing-engineering workflows, not a substitute for qualified engineering, quality, safety, or operations judgment.