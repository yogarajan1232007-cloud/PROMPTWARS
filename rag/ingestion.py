from pathlib import Path

from langchain_text_splitters import RecursiveCharacterTextSplitter


class DocumentIngestion:

    def __init__(
        self,
        chunk_size=500,
        chunk_overlap=80
    ):

        self.splitter = RecursiveCharacterTextSplitter(
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap,
            separators=["\n\n", "\n", ". ", " ", ""]
        )

    def load_text_file(self, file_path):

        path = Path(file_path)

        if not path.exists():
            raise FileNotFoundError(
                f"Knowledge file not found: {path}"
            )

        text = path.read_text(encoding="utf-8")

        if not text.strip():
            raise ValueError("Knowledge file is empty.")

        chunks = self.splitter.split_text(text)

        documents = []

        for index, chunk in enumerate(chunks):

            documents.append({
                "id": f"{path.stem}_{index}",
                "text": chunk,
                "source": path.name,
                "chunk_index": index
            })

        return documents