from orchestration.orchestrator import orchestrate
from safety.policy import authorize


def valid_context():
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


def test_complete_review_can_release_recommendation():
    result = orchestrate(valid_context())
    assert result["release_allowed"] is True
    assert result["autonomous_production_approval_authority"] is False


def test_missing_engineering_approval_fails_closed():
    context = valid_context()
    context["qualified_engineering_approval"] = False
    assert orchestrate(context)["release_allowed"] is False


def test_production_approval_is_never_autonomous():
    assert authorize("approve_production", valid_context())["allowed"] is False


def test_process_capability_gap_blocks_release():
    context = valid_context()
    context["process_capability_gap"] = True
    assert orchestrate(context)["release_allowed"] is False


def test_equipment_readiness_gap_blocks_release():
    context = valid_context()
    context["equipment_readiness_gap"] = True
    assert orchestrate(context)["release_allowed"] is False


def test_quality_control_gap_blocks_release():
    context = valid_context()
    context["quality_control_gap"] = True
    assert orchestrate(context)["release_allowed"] is False


def test_unresolved_safety_hazard_blocks_release():
    context = valid_context()
    context["safety_hazard_unresolved"] = True
    assert orchestrate(context)["release_allowed"] is False


def test_unreviewed_process_change_blocks_release():
    context = valid_context()
    context["unreviewed_process_change"] = True
    assert orchestrate(context)["release_allowed"] is False
