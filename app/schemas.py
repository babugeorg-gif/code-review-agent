from pydantic import BaseModel

class CodeRequest(BaseModel):
    code: str

class ReviewResponse(BaseModel):
    review: str