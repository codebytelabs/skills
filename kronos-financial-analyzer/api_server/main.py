"""
Kronos API Server - 入口
"""

import sys
import logging
from contextlib import asynccontextmanager
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse, FileResponse
from fastapi.staticfiles import StaticFiles

from api_server.config import get_settings
from api_server.database import init_db
from api_server.routes import router as api_router
from api_server.routes_auth import router as auth_router
from api_server.engine import kronos_engine

settings = get_settings()

# 配置日志
logging.basicConfig(
    level=logging.DEBUG if settings.debug else logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    handlers=[logging.StreamHandler(sys.stdout)],
)
logger = logging.getLogger("kronos-api")


@asynccontextmanager
async def lifespan(app: FastAPI):
    """应用生命周期：启动与关闭"""
    # 启动
    logger.info("🚀 启动 Kronos API Server...")
    logger.info(f"环境: {'DEBUG' if settings.debug else 'PRODUCTION'}")
    logger.info(f"数据库: {settings.database_url}")

    # 初始化数据库
    try:
        await init_db()
        logger.info("✅ 数据库就绪")
    except Exception as e:
        logger.error(f"❌ 数据库初始化失败: {e}")
        raise

    # 预热引擎（耗时较长，但让 startup 尽快返回）
    # 我们可以在后台预热，这里不阻塞
    logger.info("⏳ 预加载 Kronos 模型（后台进行）...")
    # 这里不等待，引擎会在首次 predict 时自动加载
    # 如果想提前加载，可以用: asyncio.create_task(preload_engine())

    logger.info("✅ API 服务已启动")

    yield

    # 关闭
    logger.info("🛑 正在关闭...")


app = FastAPI(
    title=settings.app_name,
    description="Kronos 金融预测 API",
    version="0.1.0",
    lifespan=lifespan,
)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 生产环境建议限制
    allow_methods=["*"],
    allow_headers=["*"],
)

# 注册路由
app.include_router(api_router, prefix="/api/v1")
app.include_router(auth_router)  # 已自带 /auth 前缀

# 静态文件与前端
app.mount("/static", StaticFiles(directory="api_server/static"), name="static")

@app.get("/", tags=["root"])
async def ui_root():
    return FileResponse("api_server/static/index.html")


# ── 全局异常处理 ─────────────────────────────────────────────

@app.exception_handler(Exception)
async def generic_exception_handler(request: Request, exc: Exception):
    logger.exception(f"Unhandled exception: {exc}")
    return JSONResponse(
        status_code=500,
        content={"detail": "Internal server error"},
    )


# ── 启动入口 ─────────────────────────────────────────────

if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        "api_server.main:app",
        host="0.0.0.0",
        port=8000,
        reload=settings.debug,
    )