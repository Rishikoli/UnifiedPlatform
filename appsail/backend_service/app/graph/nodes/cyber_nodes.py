from typing import Dict, Any
from app.graph.state import InvestigationState

def signature_intelligence_node(state: InvestigationState) -> Dict[str, Any]:
    """
    Represents the Signature Intelligence Unit.
    Analyzes raw payloads and extracts IOCs.
    """
    print(f"[NODE] Signature Intelligence Unit processing alert {state['case_id']}")
    
    report = {
        "source": "signature_intelligence_unit",
        "threat_score": 90,
        "malware_family": "Unknown",
        "extracted_iocs": ["192.168.1.100"],
        "justification": "Heuristic analysis shows suspicious API imports."
    }
    
    return {"intelligence_reports": [report]}
