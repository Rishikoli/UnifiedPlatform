from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter()

class InvestigationTrigger(BaseModel):
    case_id: str
    domain: str # "police" or "cyber"

@router.post("/analyze")
async def trigger_investigation(request: InvestigationTrigger):
    """
    Manually triggers the LangGraph investigation workflow for a specific case.
    This routes the case through the Intelligence Units (CAA, BPE, SIU, etc.).
    """
    from app.graph.workflow import investigation_graph
    
    # Initialize the LangGraph state
    initial_state = {
        "case_id": request.case_id,
        "domain": request.domain,
        "raw_evidence": "Sample evidence payload.",
        "extracted_entities": [],
        "intelligence_reports": [],
        "red_team_challenge": {},
        "composite_score": 0,
        "status": "INITIALIZING"
    }
    
    # Run the graph synchronously for testing
    final_state = investigation_graph.invoke(initial_state)
    
    return {"status": "Analysis completed", "case_id": request.case_id, "final_state": final_state}
