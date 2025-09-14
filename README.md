# E2E LLM Project

This project demonstrates an end-to-end implementation of a Large Language Model (LLM) integration using Model Context Protocol (MCP). It consists of a client-server architecture that allows interaction with an LLM through HTTP endpoints.

## Architecture

![alt text](knowledge_docs\mcp_arch_dig.png)

## Components

### 1. MCP Server (`mcp_server.py`)
- Implements a FastMCP server with HTTP endpoints
- Provides two tools:
  - `call_get`: Makes GET requests to httpbin.org
  - `call_post`: Makes POST requests to httpbin.org with JSON data
- Features comprehensive logging system
- Runs on `127.0.0.1:8000` with streamable HTTP transport

### 2. MCP Client (`mcp_client.py`)
- Interactive command-line interface
- Integrates with Ollama LLM (deepseek-r1:1.5b model)
- Translates user input into tool commands
- Handles both tool calls and conversational interactions
- Communicates with MCP server using JSON-RPC

## Setup

### Prerequisites
- Python virtual environment (.venv)
- Ollama running locally on port 11434
- Required Python packages (requests, etc.)

### Configuration
VS Code settings (`settings.json`):
```json
{
  "mcpServers": {
    "httpbin": {
      "command": ".venv/Scripts/python.exe",
      "args": ["mcp/mcp_server.py"],
      "transport": "streamable-http",
      "env": {
        "PYTHONUNBUFFERED": "1"
      }
    }
  }
}
```

## Usage

1. Start the MCP Server:
```bash
python mcp/mcp_server.py
```

2. In a separate terminal, run the MCP Client:
```bash
python mcp/mcp_client.py
```

3. Available commands:
- `call get` - Makes a GET request to httpbin.org
- `call post` - Makes a POST request to httpbin.org with test data

## Data Flow

```mermaid
sequenceDiagram
    participant User
    participant Client
    participant Ollama
    participant Server
    participant Httpbin

    User->>Client: Enter command
    Client->>Ollama: Send prompt
    Ollama-->>Client: Return JSON command
    Client->>Server: Make JSON-RPC call
    Server->>Httpbin: HTTP request
    Httpbin-->>Server: HTTP response
    Server-->>Client: JSON response
    Client-->>User: Formatted result
```

## Logging

The server implements a comprehensive logging system that:
- Creates logs in the `logs` directory
- Uses daily rotating log files (`mcp_server_YYYYMMDD.log`)
- Logs both to file and console
- Includes timestamps, log levels, and detailed request/response information

## Technical Details

### Error Handling
- Comprehensive try-catch blocks in server tools
- Client-side JSON parsing and validation
- Network error handling for all HTTP requests
- Proper error reporting to user

### Headers and Protocols
- Uses JSON-RPC 2.0 for client-server communication
- Proper content-type and accept headers
- Support for streaming responses
- Connection keep-alive and caching controls

## Development

The project is set up with VS Code integration, including:
- Debug configurations
- MCP server settings
- Environment configuration
- Python interpreter settings

## Future Improvements
1. Add authentication
2. Implement more tools
3. Enhance error handling
4. Add test coverage
5. Implement rate limiting
6. Add request validation
7. Enhance logging with structured data
8. Add configuration file support