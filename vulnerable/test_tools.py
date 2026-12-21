from llm import call_llm

tools = [{
    "type": "function",
    "function": {
        "name": "get_time", "description": "get the current time",
        "parameters": {"type": "object", "properties": {}}
    }
}]

reply = call_llm([{"role": "user", "content": "What time is it?"}], tools)
print(reply)