#!/usr/bin/env python3
"""
初始化数据库：创建表并（可选）创建默认管理员
"""

import asyncio
import sys
import os

# Add project root to path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from api_server.database import init_db, get_db, User, APIKey, generate_api_key
from api_server.config import get_settings


async def main():
    # 创建表
    await init_db()
    print("✅ Database tables created.")

    # 可选：创建一个默认管理员用户（如果需要）
    # 这里只是示例，实际建议通过数据库客户端手动插入
    # async with get_db() as db:
    #     admin_email = input("Admin email: ").strip()
    #     if admin_email:
    #         user = User(email=admin_email, full_name="Admin", plan="business", daily_quota=100000)
    #         db.add(user)
    #         await db.commit()
    #         await db.refresh(user)
    #         api_key = generate_api_key()
    #         key_obj = APIKey(api_key=api_key, name="Default", owner_id=user.id, plan=user.plan)
    #         db.add(key_obj)
    #         await db.commit()
    #         print(f"✅ Admin created. API Key: {api_key}")
    #         print("⚠️  Please save this key securely; it won't be shown again.")


if __name__ == "__main__":
    asyncio.run(main())