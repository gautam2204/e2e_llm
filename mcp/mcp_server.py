from mcp.server.fastmcp import FastMCP
import requests
import logging
import json
from datetime import datetime
import os

# Configure logging
log_dir = "logs"
if not os.path.exists(log_dir):
    os.makedirs(log_dir)

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(os.path.join(log_dir, f'mcp_server_{datetime.now().strftime("%Y%m%d")}.log')),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger("MCP_Server")

mcp = FastMCP(
    name="MyHttpbinMCP",
    host="127.0.0.1",
    port=8000,
    streamable_http_path="/mcp",
    stateless_http=True,
    json_response=True,
)

@mcp.tool()
def call_get():
    """Call httpbin /get endpoint"""
    logger.info(f"Tool call_get invoked")
    try:
        r = requests.get("https://httpbin.org/get")
        response = r.json()
        logger.info(f"call_get response: {json.dumps(response, indent=2)}")
        return response
    except Exception as e:
        logger.error(f"Error in call_get: {str(e)}")
        raise

@mcp.tool()
def call_post(data: dict):
    """Call httpbin /post with given JSON"""
    logger.info(f"Tool call_post invoked with data: {json.dumps(data, indent=2)}")
    try:
        r = requests.post("https://httpbin.org/post", json=data)
        response = r.json()
        logger.info(f"call_post response: {json.dumps(response, indent=2)}")
        return response
    except Exception as e:
        logger.error(f"Error in call_post: {str(e)}")
        raise

if __name__ == "__main__":
    mcp.run(transport="streamable-http")
