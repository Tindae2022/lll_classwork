from langchain_core.documents import Document
from src.config import DATA_DIR


def load_documents():
    documents = []

    for file_path in sorted(DATA_DIR.glob("*.txt")):
        text = file_path.read_text(encoding="utf-8")

        document = Document(
            page_content=text,
            metadata={"source": file_path.name},
        )
        documents.append(document)

    return documents