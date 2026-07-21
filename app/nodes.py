"""
nodes.py

Contains all LangGraph nodes for the Code Review Agent.
"""

from app.state import CodeReviewState
from app.llm import llm

def detect_language(state: CodeReviewState) -> CodeReviewState:
    prompt = f"""
Identify the programming language of the following code.
Return only the language name.

Code:
{state["code"]}
"""

    response = llm.invoke(prompt)
    state["language"] = response.content.strip()
    return state


def find_bugs(state: CodeReviewState) -> CodeReviewState:
    prompt = f"""
You are an expert software engineer.

Analyze this {state["language"]} code.

Find:
- Bugs
- Logic errors
- Runtime issues
- Edge cases

Code:
{state["code"]}
"""

    response = llm.invoke(prompt)
    state["bugs"] = response.content
    return state


def suggest_improvements(state: CodeReviewState) -> CodeReviewState:
    prompt = f"""
Review this {state["language"]} code.

Suggest improvements for:
- Readability
- Performance
- Security
- Best Practices

Code:
{state["code"]}
"""

    response = llm.invoke(prompt)
    state["improvements"] = response.content
    return state


def analyze_complexity(state: CodeReviewState) -> CodeReviewState:
    prompt = f"""
Analyze the computational complexity of this {state["language"]} code.

Provide:
- Time Complexity
- Space Complexity
- Explanation

Code:
{state["code"]}
"""

    response = llm.invoke(prompt)
    state["complexity"] = response.content
    return state


def generate_report(state: CodeReviewState) -> CodeReviewState:
    report = f"""

# Code Review Report

## Language
{state["language"]}

---

## Bugs
{state["bugs"]}

---

## Improvements
{state["improvements"]}

---

## Complexity
{state["complexity"]}
"""
    state["final_report"] = report
    return state