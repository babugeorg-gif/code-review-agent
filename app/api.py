"""
api.py

FastAPI application for the AI Code Review Agent.
"""

from fastapi import FastAPI, HTTPException

from app.graph import graph
from app.models import (
    CodeRequest,
    LanguageResponse,
    BugsResponse,
    ReviewResponse,
)

app = FastAPI(
    title="AI Code Review Agent",
    description="AI-powered code review using LangGraph + Ollama",
    version="1.0.0",
)


@app.get("/")
def root():
    """
    Root endpoint.
    """
    return {
        "message": "AI Code Review Agent is running.",
        "status": "success"
    }


@app.get("/health")
def health():
    """
    Health check endpoint.
    """
    return {
        "status": "healthy"
    }


@app.post("/detect-language", response_model=LanguageResponse)
def detect_language(request: CodeRequest):
    """
    Detect programming language.
    """
    try:
        result = graph.invoke({
            "code": request.code
        })

        return LanguageResponse(
            language=result["language"]
        )

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/find-bugs", response_model=BugsResponse)
def find_bugs(request: CodeRequest):
    """
    Detect bugs in the source code.
    """
    try:
        result = graph.invoke({
            "code": request.code
        })

        return BugsResponse(
            bugs=result["bugs"]
        )

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/review", response_model=ReviewResponse)
def review(request: CodeRequest):
    """
    Perform a complete code review.
    """
    try:
        result = graph.invoke({
            "code": request.code
        })

        return ReviewResponse(
            language=result["language"],
            bugs=result["bugs"],
            improvements=result["improvements"],
            complexity=result["complexity"],
            final_report=result["final_report"],
        )

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))