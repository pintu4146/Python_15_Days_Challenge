from typing import List, Tuple
import numpy as np
import re


class RAGApplication:
    def __init__(self):
        """
        Initialize your vector store and any other required components here.

        Hint:
        - You can store documents and their embeddings in lists.
        """
        self.documents: List[str] = []
        self.embeddings: List[np.ndarray] = []

    def _tokenize(self, text: str) -> List[str]:
        return re.findall(r"\w+", text.lower())

    def _build_vocab(self, texts: List[str]):
        words = set()
        for text in texts:
            words.update(self._tokenize(text))
        self.vocab = {word: i for i, word in enumerate(sorted(words))}

    def _embed(self, text: str) -> np.ndarray:
        vec = np.zeros(len(self.vocab))
        for word in self._tokenize(text):
            if word in self.vocab:
                vec[self.vocab[word]] += 1
        return vec

    def add_documents(self, documents: List[str]) -> None:
        self.documents.extend(documents)
        self._build_vocab(self.documents)
        self.embeddings = [self._embed(doc) for doc in self.documents]

    def _cosine_similarity(self, a: np.ndarray, b: np.ndarray) -> float:
        if np.linalg.norm(a) == 0 or np.linalg.norm(b) == 0:
            return 0.0
        return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))

    def retrieve(self, question: str, k: int = 3) -> List[str]:
        """
        Accepts a question string and an integer k, and returns the
        top-k most relevant document chunks from the vector store.

        Hint:
        - Convert the question into an embedding
        - Compute similarity between question and stored embeddings
        - You may use cosine similarity
        - Return the top-k matching documents
        """
        # called for the embed on the question from user to get embedding numpy array
        if not self.documents or k <= 0:
            return []
        question_embedding = self._embed(question)
        # calculate similarity for each documents
        scored_documents = []
        for document, embedding in zip(self.documents, self.embeddings):
            similarity = self._cosine_similarity(
                question_embedding, embedding
            )
            scored_documents.append((document, similarity))
        # to find the top k similar we can use heap or the sorting
        scored_documents.sort(
            key=lambda x: x[1],
            reverse=True
        )
        return [
            document for document, score in scored_documents[:3]
        ]

    def query(self, question: str) -> str | tuple[str, str]:
        """
        Accepts a question string and returns an answer string generated
        by querying the vector store and passing the retrieved context
        to an LLM.

        Hint:
        - Use `retrieve` to get relevant documents
        - Combine them into a single string as context
        - You can return a simple formatted answer (no real LLM needed)
        """
        relevant_documents = self.retrieve(question, k=3)
        if not relevant_documents:
            return "No relevant documetns found"
        context = "\n\n".join(relevant_documents)
        return (
            f"Questions: {question}",
            f"Answer based on retrieved context: \n"
            f"{context}"
        )




documents = [
    "Python is a programming language",
    "FastAPI is a Python web framework",
    "S3 is an AWS storage service"
]

rag = RAGApplication()

rag.add_documents(documents=documents)

print(rag.retrieve("Python FastAPI", k=2))

print(rag.query("What is FastAPI?"))
