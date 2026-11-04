from sklearn.metrics.pairwise import cosine_similarity
from app.services.tfidf_service import TFIDFService
class SimilarityService:
    def __init__(self):
        self.tfidf_service = TFIDFService()
    def calculate_similarity(self,resume_text: str,job_text: str) -> dict:
        if not isinstance(resume_text, str) or not resume_text.strip():
            raise ValueError("Resume text cannot be empty")
        if not isinstance(job_text, str) or not job_text.strip():
            raise ValueError("Job description cannot be empty")
        documents = [resume_text, job_text]
        result = self.tfidf_service.vectorize(documents)
        vectors = result["vectors"]
        similarity = cosine_similarity([vectors[0]],[vectors[1]])[0][0]
        percentage = round(float(similarity) * 100, 2)
        return {
            "similarity_score": round(float(similarity), 4),
            "similarity_percentage": percentage
        }
