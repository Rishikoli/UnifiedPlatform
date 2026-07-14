from langgraph.graph import StateGraph, END
from app.graph.state import InvestigationState
from app.graph.nodes.police_nodes import crime_analytics_node
from app.graph.nodes.cyber_nodes import signature_intelligence_node
from app.graph.nodes.shared_nodes import case_linkage_node, investigative_reasoning_node, human_review_node

def route_domain(state: InvestigationState) -> str:
    """Conditional routing function."""
    if state["domain"] == "police":
        return "police_branch"
    return "cyber_branch"

def build_investigation_graph():
    workflow = StateGraph(InvestigationState)
    
    # 1. Add Nodes
    workflow.add_node("crime_analytics_node", crime_analytics_node)
    workflow.add_node("signature_intelligence_node", signature_intelligence_node)
    workflow.add_node("case_linkage_node", case_linkage_node)
    workflow.add_node("investigative_reasoning_node", investigative_reasoning_node)
    workflow.add_node("human_review_node", human_review_node)
    
    # 2. Add Conditional Edges from START
    workflow.set_conditional_entry_point(
        route_domain,
        {
            "police_branch": "crime_analytics_node",
            "cyber_branch": "signature_intelligence_node"
        }
    )
    
    # 3. Define Standard Edges
    # Both specialized branches flow into the shared Case Linkage node
    workflow.add_edge("crime_analytics_node", "case_linkage_node")
    workflow.add_edge("signature_intelligence_node", "case_linkage_node")
    
    # Case Linkage feeds into the Red Team (IRU) to challenge the findings so far
    workflow.add_edge("case_linkage_node", "investigative_reasoning_node")
    
    # The IRU feeds into the Tribunal Judge
    workflow.add_edge("investigative_reasoning_node", "human_review_node")
    
    # The Tribunal Judge feeds to the END of the automated graph
    workflow.add_edge("human_review_node", END)
    
    # 4. Compile with Checkpointer (HITL Interrupt)
    # We interrupt BEFORE the human_review_node finishes or right after it completes.
    # We will interrupt *before* END so a human can see the state and resume it.
    
    # For now, without a DB checkpointer, we compile normally.
    # In production with Catalyst Data Store: checkpointer=CatalystSaver()
    compiled_graph = workflow.compile(interrupt_before=[]) 
    
    return compiled_graph

# Instantiate the graph singleton
investigation_graph = build_investigation_graph()
