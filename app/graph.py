from langgraph.graph import StateGraph, START, END

from app.state import CodeReviewState
from app.nodes import (
    detect_language,
    find_bugs,
    suggest_improvements,
    analyze_complexity,
    generate_report,
)

workflow = StateGraph(CodeReviewState)

workflow.add_node("language", detect_language)
workflow.add_node("bugs", find_bugs)
workflow.add_node("improvements", suggest_improvements)
workflow.add_node("complexity", analyze_complexity)
workflow.add_node("report", generate_report)

workflow.add_edge(START, "language")
workflow.add_edge("language", "bugs")
workflow.add_edge("bugs", "improvements")
workflow.add_edge("improvements", "complexity")
workflow.add_edge("complexity", "report")
workflow.add_edge("report", END)

graph = workflow.compile()