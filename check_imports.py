"""
Check if all imports work
"""
import sys

def check_imports():
    try:
        from dotenv import load_dotenv
        from langchain_openai import ChatOpenAI
        import os
        from typing import TypedDict, Literal, Dict, Annotated

        from langchain_core.messages import HumanMessage, SystemMessage
        from langgraph.graph import StateGraph, START, END
        from langgraph.checkpoint.memory import InMemorySaver
        from langgraph.graph.message import add_messages
        print("All Imports Work!")
    except Exception as e:
        print("Imports failed: ", e)
        sys.exit(1)

if __name__ == "__main__":
    check_imports()