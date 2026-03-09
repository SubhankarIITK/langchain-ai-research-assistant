from langchain_community.document_loaders import PyPDFLoader
from langchain_community.document_loaders import WebBaseLoader


def load_pdf(path):
    loader = PyPDFLoader(path)
    docs = loader.load()
    return docs


def load_web(url):
    loader = WebBaseLoader(url)
    docs = loader.load()
    return docs