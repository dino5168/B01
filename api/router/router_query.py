
from sqlalchemy import text
from fastapi import APIRouter,HTTPException, Request,status
from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from core.db.database import get_async_db
from models.Users import Users
#Request
from api.models.login_request import LoginRequest
from core.protocal.ApiResponse import ApiResponse
from api.models.user_item import UserItem

router = APIRouter(tags=["資料查詢"])


def verify_password(plain_password: str, hashed_password: str) -> bool:
    return plain_password == hashed_password


@router.get("/async-users/{user_id}")
async def get_async_user(user_id: int, db: AsyncSession = Depends(get_async_db)):
    result = await db.execute(select(Users).where(Users.id == user_id))
    user = result.scalars().first()
    if not user:
        return {"error": "User not found"}
    return user

@router.post("/login")
async def login(request: LoginRequest, db: AsyncSession = Depends(get_async_db)):
    # 查詢使用者
    result = await db.execute(select(Users).where(Users.username == request.id))
    user = result.scalars().first()
    
    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid username or password")
    
    # 驗證密碼
    if not verify_password(request.password, user.password):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid username or password")
    
    # 登入成功，返回使用者資料（建議不要回傳 password）
    return {
        "success": True,
        "message": "使用者登入成功",  
    }


@router.get("/users/{user_id}")
async def get_user(
    user_id: int,
    request: Request,
    db: AsyncSession = Depends(get_async_db),
):
    sql = request.app.state.sql.get("user.get_by_id")
    print(user_id)
    print(sql)

    result = await db.execute(
        text(sql),
        {"id": user_id},
    )

    row = result.mappings().first()

    if not row:
        raise HTTPException(status_code=404, detail="User not found")

    return row

@router.get("/users", summary="取得目前使用者資訊")
async def user():
    """
    取得使用者資訊 API

    - **user**: 使用者帳號
    - **role**: 使用者角色
    """
    return {
        "user": "test_user",
        "role": "admin"
    }

#        "id": user.id,
#        "username": user.username,
#        "email": user.email,
#        "is_active": user.is_active,
#        "is_superuser": user.is_superuser,
#        "company_id": user.company_id,
#        "created_at": user.created_at,
#        "updated_at": user.updated_at,

@router.get("/userlist", summary="使用者列表")
async def user_list(request: Request,db: AsyncSession = Depends(get_async_db)):
     # 取得 SQL
    sql = request.app.state.sql.get("user.list")
    if not sql:
        raise HTTPException(status_code=500, detail="找不到 user.list SQL 定義")
    
    print(f"執行 SQL: {sql}")
    
    try:
        result = await db.execute(text(sql))
        rows = result.mappings().all()  # mappings() 轉成 dict
    except Exception as e:
        print(f"SQL 執行錯誤: {e}")
        raise HTTPException(status_code=500, detail="查詢使用者失敗")
    
    # 轉成 Pydantic 模型
    users = [UserItem(**row) for row in rows]
    
    return ApiResponse(success=True,message="查詢使用者成功", data=users)