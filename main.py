"""
You are building a Customer Support Triage Bot. It must receive a user query,
classify the intent, and route it to the correct "department" (Function/Node).
"""
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
import os
from typing import TypedDict, Literal, Dict, Annotated

from langchain_core.messages import HumanMessage, SystemMessage
from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.graph.message import add_messages

load_dotenv()
openai_api_key = os.getenv('OPENAI_API_KEY')

# Defining `TypedDict` class for the graph state (To pass data between nodes)
class State(TypedDict):
    user_input: str
    category: str
    assistant_response: str
    messages: Annotated[list, add_messages]

# Defining llm 
llm = ChatOpenAI(
    model_name="gpt-3.5-turbo",
    openai_api_key=openai_api_key,
    temperature=0
)

# Classifier node: Analyze the input. Is it "BILLING", "TECHNICAL", or "GENERAL"?
def classify_intent(state: State) -> State:
    "Technical | Billing | General"
    system_prompt = SystemMessage(
        """
        You are a customer support triage bot.
        You must analyze the user query and classify it into one of the following categories:
        Reply with only one of the following categories:
        - Billing
        - Technical
        - General
        """
    )

    last_message = state['messages'][-1]

    messages = [system_prompt, last_message]
    response = llm.invoke(messages)

    return {
        "category": response.content.strip()
    }

# Billing node:
def billing_node(state: State) -> State:
    system_prompt = SystemMessage(
        """
        Provide a billing response to the user.
        The user query is: {user_input}
        """
    )

    messages = [system_prompt] + state['messages']
    response = llm.invoke(messages)

    return {
        "messages": [response],
        "assistant_response": response.content
    }

# Technical node:
def technical_node(state: State) -> State:
    system_prompt = SystemMessage(
        """
        Provide a technical response to the user.
        The user query is: {user_input}
        """
    )

    messages = [system_prompt] + state['messages']
    response = llm.invoke(messages)

    return {
        "messages": [response],
        "assistant_response": response.content
    }

# General node:
def general_node(state: State) -> State:
    system_prompt = SystemMessage(
        """
        You are a general support assistant. 
        Provide a general response to the user.
        The user query is {user_input}
        """
    )

    messages = [system_prompt] + state['messages']
    response = llm.invoke(messages)

    return {
        "messages": [response],
        "assistant_response": response.content
    }

def route_intent(state: State) -> Literal["billing_node", "technical_node", "general_node"]:
    category = state['category'].strip().lower()
    if category == "billing":
        return "billing_node"
    elif category == "technical":
        return "technical_node"
    elif category == "general":
        return "general_node"
    else:
        raise ValueError(f"Invalid category: {category}")

# Defining workflow:
workflow = StateGraph(State)

# Defining nodes:
workflow.add_node("classify_intent", classify_intent)
workflow.add_node("billing_node", billing_node)
workflow.add_node("technical_node", technical_node)
workflow.add_node("general_node", general_node)

# Defining start edge:
workflow.add_edge(START, "classify_intent")

# Defining conditional edges:
workflow.add_conditional_edges(
    "classify_intent",
    route_intent,
    {
        "billing_node": 'billing_node',
        "technical_node": 'technical_node',
        "general_node": 'general_node',
    }
)

# Defining end edges:
workflow.add_edge("billing_node", END)
workflow.add_edge("technical_node", END)
workflow.add_edge("general_node", END)

# Defining checkpointer for memory
checkpointer = InMemorySaver()
config = {
    "configurable": {
        "thread_id": "1"
    }
}
# Compiling the workflow:
app = workflow.compile(checkpointer=checkpointer)

# Save Workflow Diagram:
try:
    png_bytes = app.get_graph().draw_mermaid_png()

    with open("workflow.png", "wb") as f:
        f.write(png_bytes)
except Exception as e:
    print("Failed to save workflow diagram: ", e)

# Running the bot:
if __name__ == "__main__":
    print("Bot ready! Type 'q' to quit. \n")
    previous_category = None
    while True:
        user_input = input("\nUser: ")
        if user_input.lower() in ['q', 'quit', 'exit']:
            break

        inputs = {
            "messages": [HumanMessage(content=user_input)],
            "user_input": user_input}

        results = app.invoke(inputs, config=config)
        new_category = results['category']

        if new_category != previous_category:
            print("\nDefining Category...")
            print("\nCategory Detected:", results['category'])
            if new_category == "Billing":
                print("\nTransferring to Finance...")
            elif new_category == "Technical":
                print("\nTransferring to Engineering...")
            elif new_category == "General":
                print("\nTransferring to General...")
            previous_category = new_category
        print(f"\nBot: {results['assistant_response']}")