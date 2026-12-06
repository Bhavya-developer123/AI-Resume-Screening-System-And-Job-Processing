from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

class SemanticEmbeddingService:

    def __init__(self):
        self.model = SentenceTransformer("all-MiniLM-L6-v2")

    def calculate_semantic_similarity(
        self,
        resume_text: str,
        job_text: str
    ) -> dict:

        if not isinstance(resume_text, str) or not resume_text.strip():
            raise ValueError("Resume text cannot be empty")

        if not isinstance(job_text, str) or not job_text.strip():
            raise ValueError("Job description cannot be empty")

        documents = [resume_text, job_text]

        embeddings = self.model.encode(documents)

        similarity = cosine_similarity(
            [embeddings[0]],
            [embeddings[1]]
        )[0][0]

        score = float(similarity)

        percentage = round(score * 100, 2)

        return {
            "semantic_similarity_score": round(score, 4),
            "semantic_similarity_percentage": percentage,
            "embedding_dimension": int(embeddings.shape[1])
        }
