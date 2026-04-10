# Entry point for the application.
from . import app    # For application discovery.
from . import views  # For import side-effects of setting up routes.

# 迁移说明：
# 原 Flask 应用使用 'flask' 命令启动，FastAPI 需要使用 ASGI 服务器（如 uvicorn）
# 启动命令示例：uvicorn hello_app.webapp:app --reload --host 0.0.0.0 --port 5000
# 
# FastAPI 会自动生成 OpenAPI 文档，可通过以下地址访问：
# - Swagger UI: http://localhost:5000/docs
# - ReDoc: http://localhost:5000/redoc
# - OpenAPI JSON: http://localhost:5000/openapi.json
#
# Time-saver: output a URL to the VS Code terminal so you can easily Ctrl+click to open a browser
# print('http://127.0.0.1:5000/hello/VSCode')
