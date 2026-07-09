from typing import Dict, List, Any
import random

class SupplyChainTools:
    """Tools for supply chain analysis and risk assessment"""

    # Geopolitical risk data by country/region
    GEOPOLITICAL_RISK_MAP = {
        "US": 0.3,
        "EU": 0.25,
        "China": 0.6,
        "India": 0.4,
        "Russia": 0.8,
        "Middle East": 0.7,
        "Africa": 0.5,
        "Southeast Asia": 0.45,
    }

    def get_geopolitical_risk(self, location: str) -> float:
        """Get geopolitical risk score for a location"""
        for region, risk in self.GEOPOLITICAL_RISK_MAP.items():
            if region.lower() in location.lower():
                return risk
        return 0.5  # Default medium risk

    def assess_node_risk(self, node: Dict[str, Any]) -> Dict[str, Any]:
        """Assess risk for a supply chain node"""
        geo_risk = self.get_geopolitical_risk(node.get("location", ""))
        node_type_risk = {"supplier": 0.6, "manufacturer": 0.4, "distributor": 0.5, "retailer": 0.3}.get(
            node.get("node_type", "").lower(), 0.5
        )

        # Combined risk score
        combined_risk = (geo_risk * 0.6 + node_type_risk * 0.4)

        return {
            "node_id": node.get("id"),
            "node_name": node.get("name"),
            "geopolitical_risk": geo_risk,
            "node_type_risk": node_type_risk,
            "combined_risk": combined_risk,
            "risk_level": self._classify_risk(combined_risk),
        }

    def _classify_risk(self, risk_score: float) -> str:
        """Classify risk level"""
        if risk_score < 0.3:
            return "low"
        elif risk_score < 0.6:
            return "medium"
        else:
            return "high"

    def build_supply_graph(self, nodes: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Build supply chain graph from nodes"""
        assessed_nodes = [self.assess_node_risk(node) for node in nodes]

        # Calculate overall supply chain risk
        avg_risk = sum(n["combined_risk"] for n in assessed_nodes) / len(assessed_nodes) if assessed_nodes else 0

        return {
            "nodes": assessed_nodes,
            "total_nodes": len(assessed_nodes),
            "average_risk": avg_risk,
            "risk_level": self._classify_risk(avg_risk),
            "high_risk_nodes": [n for n in assessed_nodes if n["risk_level"] == "high"],
        }

    def identify_vulnerabilities(self, supply_graph: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Identify vulnerabilities in supply chain"""
        vulnerabilities = []

        for node in supply_graph.get("high_risk_nodes", []):
            vulnerabilities.append({
                "node_id": node["node_id"],
                "node_name": node["node_name"],
                "risk_score": node["combined_risk"],
                "recommendation": f"Consider diversifying suppliers in {node['node_name']} region",
            })

        return vulnerabilities
