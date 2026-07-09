import numpy as np
from sentence_transformers import SentenceTransformer
from typing import Dict, Any

class DriftTools:
    """Tools for semantic drift detection and analysis"""

    def __init__(self):
        self.model = SentenceTransformer('all-MiniLM-L6-v2')

    def embed_text(self, text: str) -> np.ndarray:
        """Generate embedding for text"""
        return self.model.encode(text, convert_to_numpy=True)

    def compute_cosine_similarity(self, embedding1: np.ndarray, embedding2: np.ndarray) -> float:
        """Compute cosine similarity between two embeddings"""
        dot_product = np.dot(embedding1, embedding2)
        norm1 = np.linalg.norm(embedding1)
        norm2 = np.linalg.norm(embedding2)
        similarity = dot_product / (norm1 * norm2)
        return float(similarity)

    def compute_drift_score(self, baseline_text: str, current_text: str) -> float:
        """Compute drift score between baseline and current text"""
        baseline_embedding = self.embed_text(baseline_text)
        current_embedding = self.embed_text(current_text)
        similarity = self.compute_cosine_similarity(baseline_embedding, current_embedding)
        # Drift score is 1 - similarity (0 = no drift, 1 = maximum drift)
        drift_score = 1 - similarity
        return float(drift_score)

    def classify_drift(self, drift_score: float) -> str:
        """Classify drift level based on score"""
        if drift_score < 0.2:
            return "minimal"
        elif drift_score < 0.4:
            return "low"
        elif drift_score < 0.6:
            return "moderate"
        elif drift_score < 0.8:
            return "high"
        else:
            return "critical"

    def analyze_drift(self, baseline_text: str, current_text: str) -> Dict[str, Any]:
        """Comprehensive drift analysis"""
        drift_score = self.compute_drift_score(baseline_text, current_text)
        classification = self.classify_drift(drift_score)

        return {
            "score": drift_score,
            "classification": classification,
            "baseline_length": len(baseline_text),
            "current_length": len(current_text),
            "length_change_percent": ((len(current_text) - len(baseline_text)) / len(baseline_text) * 100) if len(baseline_text) > 0 else 0,
        }
