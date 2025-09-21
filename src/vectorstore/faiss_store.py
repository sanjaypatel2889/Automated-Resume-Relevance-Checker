import faiss
import numpy as np
from typing import List, Tuple

class FAISSVectorStore:
    def __init__(self):
        """
        Initializes the FAISS vector store.
        The index is not created until vectors are added.
        """
        self.index = None
        self.texts = []

    def add_vectors(self, vectors: List[List[float]], texts: List[str]):
        """
        Adds vectors and their corresponding text to the FAISS index.

        Args:
            vectors (List[List[float]]): A list of embedding vectors.
            texts (List[str]): A list of corresponding text strings.
        """
        # Convert list of lists to a numpy array
        new_vectors_np = np.array(vectors).astype('float32')

        if self.index is None:
            # Create a new index if it doesn't exist
            dimension = new_vectors_np.shape[1]
            self.index = faiss.IndexFlatL2(dimension)
            print(f"Created new FAISS index with dimension: {dimension}")
        
        # Add the vectors to the index
        self.index.add(new_vectors_np)
        self.texts.extend(texts)
        print(f"Added {len(vectors)} vectors to the index. Total vectors: {self.index.ntotal}")

    def search(self, query_vector: List[float], k: int = 5) -> List[Tuple[float, str]]:
        """
        Searches the FAISS index for the k nearest neighbors to a query vector.

        Args:
            query_vector (List[float]): The embedding vector of the query.
            k (int): The number of nearest neighbors to retrieve.

        Returns:
            List[Tuple[float, str]]: A list of tuples containing the similarity score and the corresponding text.
        """
        if self.index is None or self.index.ntotal == 0:
            print("Index is empty. Cannot perform search.")
            return []

        # Convert query vector to a numpy array
        query_vector_np = np.array([query_vector]).astype('float32')
        
        # Perform the search
        distances, indices = self.index.search(query_vector_np, k)

        results = []
        for i, idx in enumerate(indices[0]):
            if idx != -1: # Ensure the index is valid
                results.append((distances[0][i], self.texts[idx]))
        return results

# Simple test case for demonstration
if __name__ == "__main__":
    # Create an instance of the vector store
    store = FAISSVectorStore()

    # Create dummy vectors and texts
    dummy_vectors = [
        [0.1, 0.2, 0.3],
        [0.4, 0.5, 0.6],
        [0.7, 0.8, 0.9],
        [0.11, 0.22, 0.33]
    ]
    dummy_texts = [
        "A vector about something.",
        "Another vector for demonstration.",
        "This is a dummy vector close to a query.",
        "A vector that is very similar to the first one."
    ]

    # Add the dummy data to the store
    store.add_vectors(dummy_vectors, dummy_texts)

    # Create a query vector
    query = [0.1, 0.2, 0.31] # This should be close to the first and fourth vectors

    # Search the store
    results = store.search(query, k=2)

    print("\nSearch Results:")
    for dist, text in results:
        print(f"  - Distance: {dist:.4f}, Text: '{text}'")