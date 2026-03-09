from rag.loaders import load_pdf
from rag.splitter import split_documents
from rag.retriever import get_retriever

from chains.rag_chain import create_rag_chain
from agents.research_agent import create_agent


def main():

    print("AI Research Assistant Started")

    pdf_path = "data/sample.pdf"

    print("Loading document...")
    documents = load_pdf(pdf_path)

    print("Splitting document...")
    chunks = split_documents(documents)

    print("Creating retriever...")
    retriever = get_retriever(chunks)

    print("Building RAG chain...")
    rag_chain = create_rag_chain(retriever)

    print("Creating agent...")
    agent = create_agent(rag_chain)

    while True:

        query = input("\nAsk a research question: ")

        if query == "exit":
            break

        response = agent.invoke({"input": query})
        # print(response["output"])

        print("\nAnswer:")
        print(response["output"])


if __name__ == "__main__":
    main()