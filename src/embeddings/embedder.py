import openai
from typing import List
from dotenv import load_dotenv
import os

# Load environment variables from .env file
load_dotenv()
openai.api_key = os.getenv("OPENAI_API_KEY")

class Embedder:
    def __init__(self, model: str = "text-embedding-3-small"):
        """
        Initializes the Embedder with a specified OpenAI model.
        """
        self.model = model

    def create_embeddings(self, texts: List[str]) -> List[List[float]]:
        """
        Converts a list of text strings into vector embeddings using the OpenAI API.

        Args:
            texts (List[str]): A list of text strings to embed.

        Returns:
            List[List[float]]: A list of embedding vectors.
        """
        try:
            # The API can handle up to 2048 texts at a time for embedding.
            # We'll send them in a single batch.
            response = openai.embeddings.create(
                input=texts,
                model=self.model
            )
            # Extract the embeddings from the response
            embeddings = [item.embedding for item in response.data]
            return embeddings
        except openai.APIError as e:
            print(f"OpenAI API Error: {e}")
            return []
        except Exception as e:
            print(f"An unexpected error occurred: {e}")
            return []

# Simple test case for demonstration
if __name__ == "__main__":
    # You must have OPENAI_API_KEY set in your .env file
    if openai.api_key:
        embedder = Embedder()
        sample_texts = [
            "This is a sample sentence for embedding.",
            "Another sentence to demonstrate the embedding process."
        ]
        embeddings = embedder.create_embeddings(sample_texts)
        if embeddings:
            print(f"Generated {len(embeddings)} embeddings.")
            print(f"Embedding length: {len(embeddings[0])}")
    else:
        print("OPENAI_API_KEY not found. Please create a .env file and add your key.")
