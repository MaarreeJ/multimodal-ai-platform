from langchain_community.document_loaders import (
    PyPDFLoader
)


def load_pdf(file_path):

    loader = PyPDFLoader(file_path)

    documents = loader.load()

    for index, doc in enumerate(documents):

        doc.metadata["page_number"] = index + 1
        doc.metadata["source"] = file_path

    return documents