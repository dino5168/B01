from mcp.server import Server, ToolError
from sqlalchemy import text
from typing import Literal, List
from models import User
from core.db.sql_registry import SQLRegistry
from core.db.database import get_async_db
import sys

server = Server("user-mcp")

@server.tool()
async def list_users(
    role: Literal["admin", "user"] | None = None
) -> List[User]:
    """
    取得使用者列表（只允許 role 過濾）
    """

    sql_registry = SQLRegistry(
        base_dir="sql",
        db_type="postgres",
    )

    sql = sql_registry.get("user.list")
    if not sql:
        raise ToolError("找不到 user.list SQL 定義")

    print(f"[MCP] 執行 SQL: {sql}", file=sys.stderr)

    try:
        async with get_async_db() as db:
            result = await db.execute(text(sql))
            rows = result.mappings().all()
    except Exception as e:
        print(f"[MCP] SQL 執行錯誤: {e}", file=sys.stderr)
        raise ToolError("查詢使用者失敗")

    # dict → User
    return [User(**row) for row in rows]
