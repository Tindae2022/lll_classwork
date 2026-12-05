from src.config import TOP_K
from src.vector_store import get_vector_store


vector_store = get_vector_store()
retriever = vector_store.as_retriever(
    search_kwargs={"k": TOP_K}
)


def retrieve(question):
    return retriever.invoke(question)