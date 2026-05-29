from pydantic import BaseModel

class QuestionRequest(BaseModel):
    question: str

class AskResponse(BaseModel):
    question: str
    answer: str