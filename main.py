from fastapi import FastAPI,UploadFile, File
from fastapi.openapi.docs import get_swagger_ui_html
from pathlib import Path

import os
## 載入設定
from api.router.router_query import router as router_query
from app.config import settings
from api.router.router_upload import router as router_upload
from middlewares.cros import setup_cors
from contextlib import asynccontextmanager
from core.db.sql_registry import SQLRegistry
from app.config import settings



# 優先看環境變數，沒設定就用預設值（這裡可以寫 Windows 路徑做開發用）
UPLOAD_PATH = settings.UPLOAD_PATH
print("UPLOAD_PATH=", UPLOAD_PATH)

# main.py
UPLOAD_DIR = Path(settings.UPLOAD_PATH)
# 加上 parents=True 是關鍵！
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
@asynccontextmanager
async def lifespan(app: FastAPI):
    app.state.sql = SQLRegistry(
        base_dir="sql",
        db_type="postgres",
    )
    yield


app = FastAPI(
    title = settings.API_TITLE,
    description=settings.API_DESC,
    version="1.0.0",
    swagger_ui_parameters={
        "defaultModelsExpandDepth": -1,  # 收起 schema
        "docExpansion": "none",          # 收起 API 章節
        "persistAuthorization": True     # 保留授權 token
    },
    lifespan=lifespan
)


# 自訂 /docs 路徑，使用黑色 CSS
@app.get("/docs", include_in_schema=False)
async def custom_swagger_ui():
    return get_swagger_ui_html(
        openapi_url=app.openapi_url,
        title="Custom Swagger UI",
        swagger_js_url="https://cdn.jsdelivr.net/npm/swagger-ui-dist@4/swagger-ui-bundle.js",
        swagger_css_url="https://cdn.jsdelivr.net/npm/swagger-ui-dist@4/swagger-ui.css",
        swagger_favicon_url="https://fastapi.tiangolo.com/img/favicon.png"
    )



# 掛載路由
app.include_router(router_query)
app.include_router(router_upload)

# 設定 CORS 中介軟體
setup_cors(app)
# 啟動: uvicorn main:app --reload
