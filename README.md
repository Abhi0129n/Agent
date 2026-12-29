# Agent
simple agent I have created to learn about agents 


# Agent

A hands-on learning repository where I build, experiment with, and commit daily progress on AI agents from scratch—starting with a minimal tool-calling loop using the Groq API.

## What's Inside (`agent.py`)

A barebones AI agent loop built without heavy frameworks to understand the core mechanics:
1. **Tool Definition:** A standard Python function (`multiply(a, b)`).
2. **Tool Schema:** A JSON schema describing the function name, purpose, and parameters so the LLM knows when and how to call it.
3. **Agent Loop:** Sends the prompt (`What is 4521 * 877?`) to `openai/gpt-oss-20b` via Groq, checks for `tool_calls`, executes the local Python function, feeds the result back into `messages` with `role: "tool"`, and loops (capped at 5 iterations) until the model returns a final answer.

## Setup & Usage

1. **Install the dependency:**
   ```bash
   pip install groq
