import numpy as np
from sklearn.metrics.pairwise import cosine_similarity

class VectorStore:
    def __init__(self, client, provider="openai"):
        self.client = client
        self.provider = provider
        self.vectors = []
        self.chunks = []

    def _get_embedding(self, text):
        text = text.replace("\n", " ")
        if self.provider == "openai":
            response = self.client.embeddings.create(
                input=[text], 
                model="text-embedding-3-small"
            )
            return response.data[0].embedding
        return [] 

    def add_knowledge(self, full_text):
        sections = [s.strip() for s in full_text.split("\n\n") if s.strip()]
        for section in sections:
            emb = self._get_embedding(section)
            self.vectors.append(emb)
            self.chunks.append(section)

    def search(self, query, top_k=2):
        query_emb = np.array(self._get_embedding(query)).reshape(1, -1)
        similarities = cosine_similarity(query_emb, self.vectors)[0]
        top_indices = np.argsort(similarities)[-top_k:][::-1]
        return "\n\n".join([self.chunks[i] for i in top_indices])