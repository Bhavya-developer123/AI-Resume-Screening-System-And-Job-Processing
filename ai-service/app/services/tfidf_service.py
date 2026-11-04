from sklearn.feature_extraction.text import TfidfVectorizer
class TFIDFService:
    def vectorize(self, documents: list) -> dict:
        if not isinstance(documents, list):
            raise ValueError("Documents must be provided as a list")
        if len(documents) < 2:
            raise ValueError("At least two documents are required")
        for document in documents:
            if not isinstance(document, str) or not document.strip():
                raise ValueError("Documents cannot be empty")
        vectorizer = TfidfVectorizer()
        tfidf_matrix = vectorizer.fit_transform(documents)
        feature_names = vectorizer.get_feature_names_out().tolist()
        vectors = tfidf_matrix.toarray().tolist()
        return {
            "features": feature_names,
            "vectors": vectors
        }
