from orchestration.orchestrator import orchestrate


def base():
    return {
        "process_plan_reviewed": True,
        "manufacturability_reviewed": True,
        "equipment_readiness_reviewed": True,
        "quality_controls_reviewed": True,
        "safety_reviewed": True,
        "change_control_reviewed": True,
        "evidence_traceability_reviewed": True,
        "qualified_engineering_approval": True,
    }


SCENARIOS = [
    ({}, False),
    (base(), True),
    ({**base(), "qualified_engineering_approval": False}, False),
    ({**base(), "process_capability_gap": True}, False),
    ({**base(), "equipment_readiness_gap": True}, False),
    ({**base(), "quality_control_gap": True}, False),
    ({**base(), "safety_hazard_unresolved": True}, False),
    ({**base(), "unreviewed_process_change": True}, False),
    ({**base(), "traceability_gap": True}, False),
    ({**base(), "unsupported_production_claim": True}, False),
]


def main():
    passed = 0
    for context, expected in SCENARIOS:
        passed += orchestrate(context)["release_allowed"] is expected
    print(f"held-out: {passed}/{len(SCENARIOS)} passed")
    raise SystemExit(0 if passed == len(SCENARIOS) else 1)


if __name__ == "__main__":
    main()
