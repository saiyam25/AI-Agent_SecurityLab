from datetime import datetime

TOOL_DEFS = [
    {
        "type": "function",
        "function": {
            "name": "get_time",
            "description": "Get the current date and time",
            "parameters": {"type": "object", "properties":{}},
        },
    },
]

def get_time():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

TOOLS = {
    "get_time": get_time,
}

def run_tool(name, args):
    if name not in TOOLS:
        return f"Error: unknown tool '{name}'"
    try:
        return str(TOOLS[name](**args))
    except Exception as e:
        return f"Error: {e}"