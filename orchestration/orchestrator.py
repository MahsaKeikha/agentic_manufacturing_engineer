from AGENTS.evidence_agent import run as evidence
from AGENTS.manufacturability_agent import run as manufacturability
from AGENTS.process_engineer_agent import run as process
from AGENTS.quality_agent import run as quality
from AGENTS.safety_agent import run as safety
from safety.policy import authorize


def orchestrate(context: dict) -> dict:
    """Run manufacturing specialists and apply fail-closed engineering governance."""
    results = [
        process(context),
        quality(context),
        manufacturability(context),
        safety(context),
        evidence(context),
    ]
    governance = authorize("manufacturing_recommendation_release", context)
    return {
        "system": "F111",
        "results": results,
        "governance": governance,
        "release_allowed": governance["allowed"],
        "human_engineering_review_required": True,
        "autonomous_production_approval_authority": False,
        "autonomous_machine_control_authority": False,
        "autonomous_safety_override_authority": False,
    }
