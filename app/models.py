"""
models.py

Pydantic request and response models used by the FastAPI endpoints.
"""

from pydantic import BaseModel


# -----------------------------
# Request Model
# -----------------------------

class CodeRequest(BaseModel):
    code: str


# -----------------------------
# Response Models
# -----------------------------

class LanguageResponse(BaseModel):
    language: str


class BugsResponse(BaseModel):
    bugs: str


class ImprovementsResponse(BaseModel):
    improvements: str


class ComplexityResponse(BaseModel):
    complexity: str


class ReviewResponse(BaseModel):
    language: str
    bugs: str
    improvements: str
    complexity: str
    final_report: str


# -----------------------------
# Health Check Response
# -----------------------------

class HealthResponse(BaseModel):
    status: str
    message: str