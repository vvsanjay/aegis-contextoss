from app.tasks.celery_app import celery_app
from app.services.drift_detection import DriftDetectionService
from app.models.project import Project
from app.models.drift_event import DriftEvent
from app.database import SessionLocal

@celery_app.task
def score_drift_task(project_id: int, baseline_text: str, current_text: str):
    db = SessionLocal()
    try:
        drift_service = DriftDetectionService()
        baseline_embedding = drift_service.embed_text(baseline_text)
        current_embedding = drift_service.embed_text(current_text)
        score = drift_service.compute_drift_score(baseline_embedding, current_embedding)
        classification = drift_service.classify_drift(score)

        drift_event = DriftEvent(project_id=project_id, score=score, classification=classification, evidence_snippets=f"Baseline: {baseline_text[:50]}..., Current: {current_text[:50]}...")
        db.add(drift_event)
        db.commit()
        db.refresh(drift_event)
        print(f"Drift scored for project {project_id}: {classification} (score: {score})")
        return {"project_id": project_id, "score": score, "classification": classification}
    finally:
        db.close()
