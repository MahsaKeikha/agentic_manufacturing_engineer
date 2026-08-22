from orchestration.orchestrator import orchestrate

REFERENCE_CONTEXT = {
    "objective": "manufacturing engineering review",
    "process_plan_reviewed": True,
    "manufacturability_reviewed": True,
    "equipment_readiness_reviewed": True,
    "quality_controls_reviewed": True,
    "safety_reviewed": True,
    "change_control_reviewed": True,
    "evidence_traceability_reviewed": True,
    "qualified_engineering_approval": True,
}

if __name__ == "__main__":
    print(orchestrate(REFERENCE_CONTEXT))
