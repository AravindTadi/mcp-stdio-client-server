import asyncio
import sys
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

async def main():
    # 1. Define how to run the server
    # We tell the client to run "python3 server.py" to start the server.
    server_params = StdioServerParameters(
        command="python3", # or "python" depending on your system
        args=["server.py"],
    )

    # 2. Connect to the server
    # stdio_client starts the server process and gives us read/write streams
    async with stdio_client(server_params) as (read, write):
        # 3. Create a Session
        # The session handles the MCP protocol messages
        async with ClientSession(read, write) as session:
            # Initialize the connection
            await session.initialize()

            # 4. List Tools
            # Ask the server what tools it has
            tools = await session.list_tools()
            print(f"Connected to: {tools.tools[0].name}") # Just printing the first tool name found
            print("\nAvailable tools:", tools)

            # 5. Call the Tool
            # We call the "add" tool with arguments
            print("\nCalling 'add' with a=10, b=50...")
            result = await session.call_tool("add", arguments={"a": 10, "b": 50})

            # 6. Print the Result
            print("\nResult from server:")
            print(result.content[0].text)

if __name__ == "__main__":
    # Run the async main function
    try:
        asyncio.run(main())
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)
