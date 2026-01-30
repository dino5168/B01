import sys
from mcp.server.stdio import stdio_server
from mymcp.users import server

if __name__ == "__main__":
    print("MCP Server 已啟動，等待 AI 呼叫...", file=sys.stderr)

    # 永遠阻塞，不結束
    try:
        stdio_server(server)
    except Exception as e:
        print(f"MCP Server 發生錯誤: {e}", file=sys.stderr)
        input("按 Enter 離開")
