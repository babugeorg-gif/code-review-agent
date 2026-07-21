"""
llm.py

Creates the shared Ollama LLM instance used by all LangGraph nodes.
"""

from langchain_ollama import ChatOllama

llm = ChatOllama(
    model="llama3.2",
    temperature=0.2,
)