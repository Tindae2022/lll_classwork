from src.llm import get_llm
from src.prompt import rag_prompt
from src.retriever import retrieve


llm = get_llm()


def format_context(documents):
    parts = []

    for doc in documents:
        source = doc.metadata.get("source", "unknown")
        parts.append(f"[Source: {source}]\n{doc.page_content}")

    return "\n\n".join(parts)


def answer_question(question):
    documents = retrieve(question)
    context = format_context(documents)

    prompt_value = rag_prompt.invoke({
        "context": context,
        "question": question,
    })

    response = llm.invoke(prompt_value)

    sources = sorted({
        doc.metadata.get("source", "unknown")
        for doc in documents
    })

    return {
        "answer": response.content,
        "sources": sources,
    }