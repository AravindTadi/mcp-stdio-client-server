from mcp.server.fastmcp import FastMCP

# 1. Create the Server
# FastMCP is a helper that makes creating servers very easy.
# We just give it a name.
mcp = FastMCP("Sum Server")

# 2. Define a Tool
# We use the @mcp.tool() decorator to tell the server "this function is a tool".
# The type hints (a: int, b: int) are VERY important. 
# They tell the server what kind of data to expect.
@mcp.tool()
def add(a: int, b: int) -> str:
    """Add two numbers together."""
    result = a + b
    return f"The sum of {a} and {b} is {result}"

# 3. Run the Server
# This starts the server and listens for commands.
if __name__ == "__main__":
    mcp.run()
