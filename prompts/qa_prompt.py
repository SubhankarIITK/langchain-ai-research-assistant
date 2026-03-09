from langchain_core.prompts import PromptTemplate


qa_prompt = PromptTemplate.from_template(
"""
You are an AI research assistant.

Use the context to answer the question.

Context:
{context}

Question:
{question}

Answer clearly and cite information from context.
"""
)