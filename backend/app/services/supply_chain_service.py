import networkx as nx
from typing import List

from app.models.supply_node import SupplyNode

class SupplyChainService:
    def build_node_graph(self, supplier_data: List[dict]) -> nx.DiGraph:
        graph = nx.DiGraph()
        for data in supplier_data:
            node = SupplyNode(**data)
            graph.add_node(node.id, name=node.name, category=node.category, location=node.location, risk_score=node.risk_score)
            # Assuming supplier_data might contain 'dependencies' or 'connections' to build edges
            # For now, just adding nodes. Edge creation logic would go here if data supported it.
        return graph

    def calculate_geopolitical_risk(self, node: SupplyNode) -> float:
        # Placeholder for actual geopolitical risk calculation
        # This would involve external data sources, AI analysis, etc.
        # For now, return a dummy score based on location or category
        if "high-risk-region" in node.location.lower():
            return 0.8
        elif "medium-risk-region" in node.location.lower():
            return 0.5
        return 0.2

    def find_critical_path_vulnerabilities(self, graph: nx.DiGraph) -> List[SupplyNode]:
        # Placeholder for critical path analysis
        # This would involve graph algorithms to identify single points of failure or high-risk paths
        vulnerable_nodes = []
        for node_id in graph.nodes:
            node_data = graph.nodes[node_id]
            if node_data.get("risk_score", 0.0) > 0.6: # Example threshold
                vulnerable_nodes.append(SupplyNode(id=node_id, name=node_data["name"], project_id=1)) # Dummy project_id
        return vulnerable_nodes
