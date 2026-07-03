import numpy as np
from sentence_transformers import SentenceTransformer
from typing import Literal, List

from app.models.drift_event import DriftEvent

class DriftDetectionService:
    def __init__(self):
        self.model = SentenceTransformer("all-MiniLM-L6-v2")

    def embed_text(self, text: str) -> np.ndarray:
        return self.model.encode(text)

    def compute_cosine_distance(self, embedding1: np.ndarray, embedding2: np.ndarray) -> float:
        # Cosine distance is 1 - cosine similarity
        # Ensure embeddings are normalized for cosine similarity calculation
        embedding1_norm = np.linalg.norm(embedding1)
        embedding2_norm = np.linalg.norm(embedding2)

        if embedding1_norm == 0 or embedding2_norm == 0:
            return 1.0  # Max distance if one embedding is zero vector

        cosine_similarity = np.dot(embedding1, embedding2) / (embedding1_norm * embedding2_norm)
        return 1 - cosine_similarity

    def compute_drift_score(self, baseline_embedding: np.ndarray, current_embedding: np.ndarray) -> float:
        return self.compute_cosine_distance(baseline_embedding, current_embedding)

    def classify_drift(self, score: float) -> Literal["none", "low", "medium", "high"]:
        if score < 0.15:
            return "none"
        elif 0.15 <= score < 0.30:
            return "low"
        elif 0.30 <= score < 0.50:
            return "medium"
        else:
            return "high"

    def generate_drift_event(self, project_id: int, score: float, evidence_snippets: List[str]) -> DriftEvent:
        classification = self.classify_drift(score)
        # In a real scenario, evidence_snippets would be serialized to JSON
        return DriftEvent(project_id=project_id, score=score, classification=classification, evidence_snippets=str(evidence_snippets))
