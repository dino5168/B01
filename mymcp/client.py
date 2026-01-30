import asyncio
from mcp.client.stdio import StdioServerParameters, stdio_client
from mcp.client.session import ClientSession


async def main():
    # 1️⃣ 告訴 Client：Server 怎麼啟動
    server_params = StdioServerParameters(
        command=["python", "main_mcp.py"],
    )

    # 2️⃣ 建立 stdio client（啟動 subprocess）
    async with stdio_client(server_params) as (read, write):
        # 3️⃣ 建立 MCP session
        async with ClientSession(read, write) as session:

            # 4️⃣ 初始化（非常重要）
            await session.initialize()

            # 5️⃣ 列出 Server 提供的 tools
            tools = await session.list_tools()
            print("Available tools:")
            for tool in tools.tools:
                print("-", tool.name)

            # 6️⃣ 呼叫 tool
            result = await session.call_tool(
                name="list_users",
                arguments={"role": "admin"},
            )

            print("\nTool result:")
            print(result.content)


if __name__ == "__main__":
    asyncio.run(main())
    input("\nPress Enter to exit...")
