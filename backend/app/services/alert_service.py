from typing import List
from app.models.alert import Alert

class AlertService:
    def generate_alert(self, project_id: int, title: str, description: str, severity: str) -> Alert:
        # In a real scenario, this would persist the alert to the database
        return Alert(project_id=project_id, title=title, description=description, severity=severity)

    def get_alerts_for_project(self, project_id: int, severity: str = None) -> List[Alert]:
        # Placeholder for fetching alerts from the database
        # For now, return dummy alerts
        if project_id == 1:
            alerts = [
                Alert(id=1, project_id=1, title="High Drift Detected", description="Project scope has drifted significantly.", severity="high"),
                Alert(id=2, project_id=1, title="Supply Node Risk Increase", description="Geopolitical risk increased for key supplier.", severity="medium")
            ]
            if severity:
                return [alert for alert in alerts if alert.severity == severity]
            return alerts
        return []
