# LangGraph: AI Agent Orchestration with Conditional State Graph
<p align="center">
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white"/>
  <img src="https://img.shields.io/badge/LangChain-0B3C5D?style=for-the-badge&logo=langchain&logoColor=white"/>
  <img src="https://img.shields.io/badge/LangGraph-4B8BBE?style=for-the-badge&logo=langgraph&logoColor=white"/>
  <img src="https://img.shields.io/badge/OpenAI-000000?style=for-the-badge&logo=openai&logoColor=white"/>
</p>

## Overview
A production-ready implementation of a **Conditional State Graph** using **LangGraph** and **LangChain**.
This AI Agent uses semantic routing to triage user queries into specific workflows while maintaining conversational memory across interactions.

### Quick Start 

```bash
# Install dependencies
pip install -r requirements.txt

# Copy the .env.example to .env and fill in the values
# You can get your OpenAI API key from https://platform.openai.com/account/api-keys
cp .env.example .env

# Run the app
python3 main.py
```

## Project Description
This project serves as a reference implementation to demonstrate advanced AI Orchestration using LangGraph and LangChain. 

The **goal** was to create a **Customer Support Triage AI Agent** to analyze a user query and classify it into one of three categories: **BILLING**, **TECHNICAL**, or **GENERAL**. Based on the classification, the AI Agent would route the query to the appropriate department (node).

This project is based on **Conditional State Graph** for the workflow implementation. Where the **State** is the graph state (To pass data between nodes), the **Node** is the function that processes the input, and the **Edge** is the connection between nodes.

The **Workflow** is defined as a **StateGraph** object, where the **START** and **END** are the entry and exit points of the workflow.

The **Checkpointer** is used to save the state of the workflow, so that the bot **maintains context** from previous messages between interactions.

The **LLM** is used to process the input and generate the output.

![Workflow](workflow.png)

## Key Features
- **Deterministic Routing:** An AI Agent processes user queries and use semantic routing to route requests to **specialized nodes**.
- **State Persistence:** Through the implementation of `InMemorySaver`, the bot maintains context from previous messages between interactions. 
- **Cyclic Graph:** Built on the **LangGraph** architecture to handle non-linear conversational flows.

## Tech Stack
- **Agent Orchestration:** LangGraph, LangChain
- **LLM:** OpenAI's `gpt-3.5-turbo`
- **State Management:** TypeDict, Checkpointers

## Project Structure
- `main.py`: Contains the Graph definition, Nodes, Conditional Logic, and the Workflow.
- `check_imports.py`: Quick script to check if all imports work.
- `workflow.png`: Workflow diagram.

## References
- [LangChain Graphs](https://reference.langchain.com/python/langgraph/graphs/)

## Author
[Luis Fernando Torres](https://github.com/luuisotorres)

[![LinkedIn](https://img.shields.io/badge/LinkedIn-0077B5?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/luuisotorres/)
[![Medium](https://img.shields.io/badge/Medium-12100E?style=for-the-badge&logo=medium&logoColor=white)](https://medium.com/@luuisotorres)
[![Kaggle](https://img.shields.io/badge/Kaggle-20BEFF?style=for-the-badge&logo=kaggle&logoColor=white)](https://www.kaggle.com/lusfernandotorres)
[![Hugging Face](https://img.shields.io/badge/_Hugging_Face-FFD21E?style=for-the-badge&logo=huggingface&logoColor=black)](https://huggingface.co/luisotorres)

## License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.