from typing import TypedDict, Annotated, List, Dict, Any
import operator

class InvestigationState(TypedDict):
    """
    The state dictionary that is passed through the LangGraph workflow.
    """
    case_id: str
    domain: str  # "police" or "cyber"
    raw_evidence: str
    
    # Using Annotated with operator.add allows multiple nodes to append to lists in parallel
    extracted_entities: Annotated[List[Dict[str, Any]], operator.add]
    intelligence_reports: Annotated[List[Dict[str, Any]], operator.add]
    
    red_team_challenge: Dict[str, Any]
    composite_score: int
    status: str
