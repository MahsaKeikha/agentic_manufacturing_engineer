from AGENTS.process_engineer_agent import run as a1
from AGENTS.quality_agent import run as a2
from AGENTS.manufacturability_agent import run as a3
from AGENTS.safety_agent import run as a4
from AGENTS.evidence_agent import run as a5

def orchestrate(context):
    return [a(context) for a in (a1,a2,a3,a4,a5)]
