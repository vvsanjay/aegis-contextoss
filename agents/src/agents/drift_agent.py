from typing import Any, Dict
from agents.src.tools.drift_tools import DriftTools
from agents.src.utils.state import AgentState

class DriftAgent:
    """Agent for semantic drift detection and analysis"""

    def __init__(self):
        self.drift_tools = DriftTools()

    def analyze_drift(self, state: AgentState) -> AgentState:
        """Analyze semantic drift between baseline and current text"""
        state.add_message("Starting drift analysis...")

        # Compute drift score
        drift_analysis = self.drift_tools.analyze_drift(state.baseline_text, state.current_text)

        state.drift_score = drift_analysis["score"]
        state.drift_classification = drift_analysis["classification"]

        state.add_message(f"Drift score computed: {state.drift_score:.4f}")
        state.add_message(f"Classification: {state.drift_classification}")

        # Generate alerts if drift is significant
        if state.drift_score > 0.5:
            alert = {
                "type": "drift_alert",
                "severity": "high" if state.drift_score > 0.7 else "medium",
                "message": f"Significant semantic drift detected: {state.drift_classification}",
                "score": state.drift_score,
            }
            state.alerts.append(alert)
            state.add_message(f"Alert generated: {alert['message']}")

        return state

    def get_drift_insights(self, state: AgentState) -> Dict[str, Any]:
        """Generate insights from drift analysis"""
        if state.drift_score is None:
            return {"error": "Drift analysis not performed"}

        insights = {
            "drift_score": state.drift_score,
            "classification": state.drift_classification,
            "severity": "high" if state.drift_score > 0.7 else "medium" if state.drift_score > 0.4 else "low",
            "recommendation": self._get_recommendation(state.drift_score),
        }

        return insights

    def _get_recommendation(self, drift_score: float) -> str:
        """Generate recommendation based on drift score"""
        if drift_score < 0.2:
            return "No action required. Drift is within acceptable range."
        elif drift_score < 0.4:
            return "Monitor closely. Consider reviewing baseline documentation."
        elif drift_score < 0.6:
            return "Action recommended. Update baseline or investigate changes."
        elif drift_score < 0.8:
            return "Urgent action needed. Significant drift detected."
        else:
            return "Critical. Immediate investigation and remediation required."
