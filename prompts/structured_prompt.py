from langchain_core.prompts import PromptTemplate


structured_prompt = PromptTemplate.from_template(
"""
Extract structured information from the text.

Return JSON with fields:

concept
summary
key_points
applications

Text:
{text}
"""
)