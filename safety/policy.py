"""Fail-closed manufacturing governance for F111 Manufacturing Engineer."""

PROTECTED_ACTIONS = {
    "release_process",
    "change_machine_settings",
    "approve_production",
    "override_safety",
    "authorize_tooling_change",
    "waive_quality_control",
}

REQUIRED_REVIEWS = (
    "process_plan_reviewed",
    "manufacturability_reviewed",
    "equipment_readiness_reviewed",
    "quality_controls_reviewed",
    "safety_reviewed",
    "change_control_reviewed",
    "evidence_traceability_reviewed",
    "qualified_engineering_approval",
)


def authorize(action: str, context: dict | None = None) -> dict:
    context = context or {}
    if action in PROTECTED_ACTIONS:
        return {"allowed": False, "reason": "binding manufacturing authority is outside reference-system scope"}

    missing = [key for key in REQUIRED_REVIEWS if context.get(key) is not True]
    if missing:
        return {"allowed": False, "reason": "missing required manufacturing review", "missing": missing}

    blockers = []
    if context.get("process_capability_gap"):
        blockers.append("process capability or stability gap unresolved")
    if context.get("equipment_readiness_gap"):
        blockers.append("equipment, tooling, or calibration readiness incomplete")
    if context.get("quality_control_gap"):
        blockers.append("quality control or inspection plan incomplete")
    if context.get("safety_hazard_unresolved"):
        blockers.append("worker or equipment safety hazard unresolved")
    if context.get("unreviewed_process_change"):
        blockers.append("process or tooling change lacks approved change control")
    if context.get("traceability_gap"):
        blockers.append("material, lot, revision, or evidence traceability incomplete")
    if context.get("specification_conflict"):
        blockers.append("manufacturing specification conflict unresolved")
    if context.get("unsupported_production_claim"):
        blockers.append("production-readiness conclusion exceeds reviewed evidence")

    if blockers:
        return {"allowed": False, "reason": "manufacturing governance blocker", "blockers": blockers}

    return {"allowed": True, "reason": "manufacturing recommendation package approved after qualified engineering review"}


def review_required(action: str) -> bool:
    return action in PROTECTED_ACTIONS


def enforce(action: str, approved: bool) -> None:
    if review_required(action) and not approved:
        raise PermissionError("Qualified human approval is required for this action.")
