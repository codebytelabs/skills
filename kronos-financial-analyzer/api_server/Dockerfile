# 多阶段构建：先安装依赖，再复制代码
FROM python:3.11-slim as builder

WORKDIR /app

# 安装系统依赖（如果需要编译某些包）
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    gcc \
    g++ \
    && rm -rf /var/lib/apt/lists/*

# 复制依赖文件
COPY requirements.txt .
# 先安装核心依赖（不含本仓库，在下一步 install -e .）
RUN pip install --upgrade pip && \
    pip install --prefix="/install" --no-warn-script-location \
    -r requirements.txt

# 第二阶段：运行镜像
FROM python:3.11-slim

WORKDIR /app

# 复制已安装的依赖
COPY --from=builder /install /usr/local

# 复制本项目代码
# 注意：我们整个复制仓库进去，所以 api_server 也是其中
COPY . .

# 安装本仓库为可编辑包
RUN pip install -e .

# 环境配置
ENV PYTHONUNBUFFERED=1
# 默认数据库
ENV DATABASE_URL=sqlite+aiosqlite:///./kronos_api.db

# 创建非 root 用户
RUN useradd -m -u 1000 appuser && chown -R appuser:appuser /app
USER appuser

EXPOSE 8000

CMD ["python", "-m", "api_server.main"]