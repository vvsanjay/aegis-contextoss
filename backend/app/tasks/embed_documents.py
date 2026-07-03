from app.tasks.celery_app import celery_app
from app.services.drift_detection import DriftDetectionService

@celery_app.task
def embed_documents_task(document_id: int, text_content: str):
    drift_service = DriftDetectionService()
    embedding = drift_service.embed_text(text_content)
    # In a real application, store the embedding in the database or a vector store
    print(f"Document {document_id} embedded. Embedding shape: {embedding.shape}")
    return {"document_id": document_id, "embedding_shape": embedding.shape}
