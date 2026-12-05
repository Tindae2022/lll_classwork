from langchain_core.prompts import ChatPromptTemplate


rag_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
You are the University AI Student Assistant.

Answer the student's question using only the supplied context.
Do not invent university policies.

If the context does not contain enough information, say:
"I do not have enough information in the university knowledge base."

Use simple and clear English.
""",
    ),
    (
        "human",
        """
CONTEXT:
{context}

QUESTION:
{question}
""",
    ),
])