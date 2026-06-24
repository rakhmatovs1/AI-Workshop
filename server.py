from mcp.server.fastmcp import FastMCP

from tools.docker_tools import get_container_logs
from tools.db_tools import query_test_db

mcp = FastMCP("qa-tools")

mcp.tool()(get_container_logs)
mcp.tool()(query_test_db)

if __name__ == "__main__":
    mcp.run()