from pydantic import BaseModel
from typing import List


class SummarizationState(BaseModel):
    input_text: str
    chunks: List[str] = []
    chunk_summaries: List[str] = []
    merged_summary: str = ""
    refined_summary: str = ""
    max_length: int = 200
