from langchain_chroma import Chroma

from src.load_documents import load_documents
from src.chunking import split_documents
from src.embeddings import get_embedding_model
from src.config import CHROMA_DIR


COLLECTION_NAME = "university_knowledge"


def ingest():
    print("Loading documents...")
    documents = load_documents()

    print(f"Loaded {len(documents)} documents")

    print("Splitting documents...")
    chunks = split_documents(documents)

    print(f"Created {len(chunks)} chunks")

    embeddings = get_embedding_model()

    print("Creating vector database...")

    Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        collection_name=COLLECTION_NAME,
        persist_directory=str(CHROMA_DIR)
    )

    print("Ingestion completed successfully!")
    print(f"Stored {len(chunks)} chunks in ChromaDB.")


if __name__ == "__main__":
    ingest()