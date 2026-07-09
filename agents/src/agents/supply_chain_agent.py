from typing import Any, Dict, List
from agents.src.tools.supply_chain_tools import SupplyChainTools
from agents.src.utils.state import AgentState

class SupplyChainAgent:
    """Agent for supply chain analysis and risk assessment"""

    def __init__(self):
        self.supply_tools = SupplyChainTools()

    def analyze_supply_chain(self, state: AgentState, nodes: List[Dict[str, Any]]) -> AgentState:
        """Analyze supply chain for risks and vulnerabilities"""
        state.add_message("Starting supply chain analysis...")

        # Build supply chain graph
        supply_graph = self.supply_tools.build_supply_graph(nodes)
        state.intent_graph = supply_graph

        state.add_message(f"Analyzed {supply_graph['total_nodes']} supply chain nodes")
        state.add_message(f"Average risk level: {supply_graph['risk_level']}")

        # Identify vulnerabilities
        vulnerabilities = self.supply_tools.identify_vulnerabilities(supply_graph)

        if vulnerabilities:
            state.add_message(f"Identified {len(vulnerabilities)} high-risk nodes")
            for vuln in vulnerabilities:
                alert = {
                    "type": "supply_chain_alert",
                    "severity": "high",
                    "message": vuln["recommendation"],
                    "node_id": vuln["node_id"],
                    "risk_score": vuln["risk_score"],
                }
                state.alerts.append(alert)

        state.risk_assessment = {
            "supply_graph": supply_graph,
            "vulnerabilities": vulnerabilities,
            "overall_risk": supply_graph["risk_level"],
        }

        return state

    def get_supply_chain_insights(self, state: AgentState) -> Dict[str, Any]:
        """Generate insights from supply chain analysis"""
        if state.risk_assessment is None:
            return {"error": "Supply chain analysis not performed"}

        supply_graph = state.risk_assessment.get("supply_graph", {})
        vulnerabilities = state.risk_assessment.get("vulnerabilities", [])

        insights = {
            "total_nodes": supply_graph.get("total_nodes", 0),
            "average_risk": supply_graph.get("average_risk", 0),
            "overall_risk_level": supply_graph.get("risk_level", "unknown"),
            "high_risk_nodes_count": len(supply_graph.get("high_risk_nodes", [])),
            "vulnerabilities_count": len(vulnerabilities),
            "recommendations": [v["recommendation"] for v in vulnerabilities],
        }

        return insights

    def recommend_mitigation(self, state: AgentState) -> List[str]:
        """Generate mitigation recommendations"""
        recommendations = []

        if state.risk_assessment is None:
            return recommendations

        vulnerabilities = state.risk_assessment.get("vulnerabilities", [])

        for vuln in vulnerabilities:
            if vuln["risk_score"] > 0.7:
                recommendations.append(f"Urgent: Diversify suppliers in {vuln['node_name']} region")
            else:
                recommendations.append(f"Monitor: Increase oversight for {vuln['node_name']}")

        return recommendations
