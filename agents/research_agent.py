from langchain_classic.agents import create_tool_calling_agent, AgentExecutor
from langchain_core.tools import tool
from langchain_core.prompts import ChatPromptTemplate

from chains.rag_chain import get_llm
from tools.search_tool import get_search_tool


def create_agent(rag_chain):

    llm = get_llm()
    search = get_search_tool()

    @tool
    def document_qa(query: str) -> str:
        """Answer questions from uploaded documents."""
        return rag_chain.invoke(query)

    @tool
    def web_search(query: str) -> str:
        """Search the internet for research information."""
        return search.run(query)

    tools = [document_qa, web_search]

    prompt = ChatPromptTemplate.from_messages([
        ("system", "You are a helpful research assistant."),
        ("human", "{input}"),
        ("placeholder", "{agent_scratchpad}")
    ])

    agent = create_tool_calling_agent(
        llm,
        tools,
        prompt
    )

    agent_executor = AgentExecutor(
        agent=agent,
        tools=tools,
        verbose=True
    )

    return agent_executor