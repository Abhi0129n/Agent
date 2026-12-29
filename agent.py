import json
from groq import Groq

client = Groq()
MODEL = "openai/gpt-oss-20b"  # any tool-calling model from Groq's model list

# 1. A tool is a normal function
def multiply(a: float, b: float):
    return a * b

# 2. Describe it so the model knows it exists
tools = [{"type": "function", "function": {
    "name": "multiply",
    "description": "Multiply two numbers",
    "parameters": {"type": "object",
        "properties": {"a": {"type": "number"}, "b": {"type": "number"}},
        "required": ["a", "b"]}}}]

# 3. The loop
messages = [{"role": "user", "content": "What is 4521 * 877?"}]
for _ in range(5):  # cap so it can't loop forever
    msg = client.chat.completions.create(
        model=MODEL, messages=messages, tools=tools).choices[0].message
    messages.append(msg)
    if not msg.tool_calls:
        print(msg.content)
        break
    for call in msg.tool_calls:
        result = multiply(**json.loads(call.function.arguments))
        messages.append({"role": "tool", "tool_call_id": call.id,
                         "content": str(result)})
        print("Tool used:", call.function.name, call.function.arguments, "->", result)