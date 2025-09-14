import requests
import json

MCP_URL = "http://127.0.0.1:8000/mcp"
OLLAMA_URL = "http://localhost:11434/v1/completions"

def extract_json_from_response(text):
    """Extract JSON from response text, ignoring any extra narrative."""
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        import re
        json_pattern = r'\[.*\]'
        match = re.search(json_pattern, text, re.DOTALL)
        if match:
            try:
                return json.loads(match.group())
            except json.JSONDecodeError:
                return None
    return None

def send_to_ollama(prompt):
    data = {
        "model": "deepseek-r1:1.5b",
        "prompt": prompt,
        "max_tokens": 200,
        "temperature": 0.0,
        # 👇 Forces Ollama to return only JSON (if supported)
        "format": "json"
    }
    resp = requests.post(OLLAMA_URL, json=data)
    response_json = resp.json()

    if "choices" in response_json and len(response_json["choices"]) > 0:
        text = response_json["choices"][0].get("text", "")
        return extract_json_from_response(text)
    return None

def call_tool(tool_name, arguments):
    payload = {
        "jsonrpc": "2.0",
        "id": 1,
        "method": "tools/call",
        "params": {"name": tool_name, "arguments": arguments}
    }
    resp = requests.post(
        MCP_URL,
        json=payload,
         headers = {
        "Content-Type": "application/json",
        "Accept": "application/json, text/event-stream",
        "Connection": "keep-alive",
        "Cache-Control": "no-cache"
    }
    )
    return resp.json()

while True:
    user_input = input("You: ")
    prompt = f"""
Input: {user_input}

Return a JSON array of tool requests.
Rules:
- If input contains 'call get': return [{{"command": "call_get", "params": []}}]
- If input contains 'call post': return [{{"command": "call_post", "params": [{{"data": "test_data"}}]}}]
Only output valid JSON. No text, no explanations.
"""
    tool_requests = send_to_ollama(prompt)

    if tool_requests and isinstance(tool_requests, list):
        for tool_request in tool_requests:
            if "command" in tool_request:
                tool_name = tool_request["command"]
                arguments = tool_request.get("params", [])
                args_dict = arguments[0] if arguments else {}
                result = call_tool(tool_name, args_dict)
                print("[Tool Result]:", json.dumps(result, indent=2))
    else:
        print("Error: Could not parse a valid tool request from the response")
