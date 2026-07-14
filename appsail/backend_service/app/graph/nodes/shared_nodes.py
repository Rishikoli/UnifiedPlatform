from typing import Dict, Any
from app.graph.state import InvestigationState

def case_linkage_node(state: InvestigationState) -> Dict[str, Any]:
    print(f"[NODE] Case Linkage Unit analyzing {state['case_id']}")
    report = {
        "source": "case_linkage_unit",
        "linked_cases": ["FIR-2023-112"],
        "confidence": 95,
        "justification": "Exact match on extracted property in OKF Graph."
    }
    return {"intelligence_reports": [report]}

def investigative_reasoning_node(state: InvestigationState) -> Dict[str, Any]:
    """
    The Red Team node. Runs after primary nodes and generates counter-hypotheses.
    """
    print(f"[NODE] Investigative Reasoning Unit challenging findings for {state['case_id']}")
    challenge = {
        "alternative_hypothesis": "Legitimate Admin Activity",
        "counter_evidence_summary": "API imports match known IT management tool profiles.",
        "disagreement_severity_score": 8
    }
    # This node writes to a specific state field, not the general reports list
    return {"red_team_challenge": challenge}

def human_review_node(state: InvestigationState) -> Dict[str, Any]:
    """
    The Tribunal Judge. Compiles everything and prepares for the HITL pause.
    """
    print(f"[NODE] Tribunal Judge compiling brief for {state['case_id']}")
    
    # Simple mock aggregation logic
    base_score = 50
    for report in state.get("intelligence_reports", []):
        if report.get("threat_score"):
            base_score = max(base_score, report["threat_score"])
        elif report.get("gravity") == "High":
            base_score = 85
            
    # Adjust score based on Red Team challenge severity
    challenge = state.get("red_team_challenge", {})
    if challenge.get("disagreement_severity_score", 0) > 7:
        base_score -= 15 # Lower confidence due to strong alternative hypothesis
        
    return {
        "composite_score": base_score,
        "status": "AWAITING_HUMAN_REVIEW"
    }
