from typing import Any, Dict, List
from agents.src.agents.drift_agent import DriftAgent
from agents.src.agents.supply_chain_agent import SupplyChainAgent
from agents.src.utils.state import AgentState

class AgentOrchestrator:
    """Orchestrates multiple agents for comprehensive analysis"""

    def __init__(self):
        self.drift_agent = DriftAgent()
        self.supply_chain_agent = SupplyChainAgent()

    def run_analysis(
        self,
        project_id: int,
        baseline_text: str,
        current_text: str,
        supply_nodes: List[Dict[str, Any]] = None,
    ) -> Dict[str, Any]:
        """Run comprehensive analysis using all agents"""

        # Initialize state
        state = AgentState(
            project_id=project_id,
            baseline_text=baseline_text,
            current_text=current_text,
            supply_nodes=supply_nodes or [],
        )

        state.add_message("Starting comprehensive analysis...")

        # Run drift analysis
        state = self.drift_agent.analyze_drift(state)

        # Run supply chain analysis if nodes provided
        if supply_nodes:
            state = self.supply_chain_agent.analyze_supply_chain(state, supply_nodes)

        state.add_message("Analysis complete")

        # Compile results
        results = {
            "project_id": state.project_id,
            "drift_analysis": {
                "score": state.drift_score,
                "classification": state.drift_classification,
                "insights": self.drift_agent.get_drift_insights(state),
            },
            "supply_chain_analysis": self.supply_chain_agent.get_supply_chain_insights(state) if supply_nodes else None,
            "alerts": state.alerts,
            "messages": state.messages,
            "timestamp": state.timestamp.isoformat(),
        }

        return results

    def get_recommendations(self, state: AgentState) -> Dict[str, List[str]]:
        """Get all recommendations from agents"""
        recommendations = {
            "drift_recommendations": [self.drift_agent.get_drift_insights(state).get("recommendation", "")],
            "supply_chain_recommendations": self.supply_chain_agent.recommend_mitigation(state),
        }

        return recommendations
