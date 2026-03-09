from langchain_core.output_parsers import JsonOutputParser
from pydantic import BaseModel, Field


class ResearchOutput(BaseModel):

    concept: str = Field(description="main concept")
    summary: str = Field(description="summary of topic")
    key_points: list = Field(description="important points")
    applications: list = Field(description="applications")


parser = JsonOutputParser(pydantic_object=ResearchOutput)