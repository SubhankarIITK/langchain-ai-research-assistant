from langchain_groq import ChatGroq
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv

from prompts.qa_prompt import qa_prompt

load_dotenv()


def get_llm():

    llm = ChatGroq(
        model="llama-3.1-8b-instant",
        temperature=0
    )

    return llm


def create_rag_chain(retriever):

    llm = get_llm()

    rag_chain = (
        {
            "context": retriever,
            "question": RunnablePassthrough()
        }
        | qa_prompt
        | llm
        | StrOutputParser()
    )

    return rag_chain