import sys
import os

# Add the backend_service directory to sys.path so 'app' can be imported
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app.graph.workflow import investigation_graph
import json

def run_test():
    print("=== STARTING LANGGRAPH POLICE DOMAIN TEST ===\n")
    
    initial_state_police = {
        "case_id": "FIR-TEST-001",
        "domain": "police",
        "raw_evidence": "Victim reported a vehicle theft at Sector 4.",
        "extracted_entities": [],
        "intelligence_reports": [],
        "red_team_challenge": {},
        "composite_score": 0,
        "status": "INITIALIZING"
    }
    
    print(f"Initial State:\n{json.dumps(initial_state_police, indent=2)}\n")
    
    final_state = investigation_graph.invoke(initial_state_police)
    
    print("\n=== FINAL STATE ===")
    print(json.dumps(final_state, indent=2))
    print("\nTest completed successfully!")

if __name__ == "__main__":
    run_test()
