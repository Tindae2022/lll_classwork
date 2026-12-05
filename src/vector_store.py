from langchain_chroma import Chroma
from src.embeddings import get_embedding_model
from src.config import CHROMA_DIR

COLLECTION_NAME = "university_knowledge"


def get_vector_store():
    embeddings = get_embedding_model()

    vector_store = Chroma(
        collection_name=COLLECTION_NAME,
        embedding_function=embeddings,
        persist_directory=str(CHROMA_DIR)
    )

    return vector_store