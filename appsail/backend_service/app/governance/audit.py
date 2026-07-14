import uuid
from datetime import datetime
from typing import Dict, Any

def write_to_immutable_ledger(action_type: str, actor_id: str, case_id: str, details: Dict[str, Any]) -> str:
    """
    Represents the Audit Agent's core tool.
    Appends an immutable record of an AI or Human action to the Catalyst Data Store.
    """
    receipt_id = str(uuid.uuid4())
    timestamp = datetime.utcnow().isoformat()
    
    audit_entry = {
        "receipt_id": receipt_id,
        "timestamp": timestamp,
        "action_type": action_type, # e.g., "AI_RISK_SCORING", "HUMAN_VERDICT", "PII_REDACTION"
        "actor_id": actor_id, # "crime_analytics_agent" or "Officer_John"
        "case_id": case_id,
        "details": details
    }
    
    # TODO: Implement Catalyst Data Store insertion logic here
    # Example: catalyst_app.datastore().table('AuditLedger').insert_row(audit_entry)
    
    print(f"[AUDIT LOG] {receipt_id} | {actor_id} performed {action_type} on {case_id}")
    return receipt_id

def log_ai_decision(agent_name: str, case_id: str, inputs: Dict[str, Any], outputs: Dict[str, Any], trace: str):
    """
    Wrapper to specifically log decisions made by Intelligence Units to ensure explainability.
    """
    details = {
        "inputs_used": inputs,
        "outputs_generated": outputs,
        "reasoning_trace": trace
    }
    return write_to_immutable_ledger("AI_DECISION", agent_name, case_id, details)
