"""
In this sample, the FastAPI app object is contained within the hello_app *module*;
that is, hello_app contains an __init__.py along with relative imports. Because
of this structure, a file like webapp.py cannot be run directly as the startup
file through Gunicorn/Uvicorn; the result is "Attempted relative import in non-package".

The solution is to provide a simple alternate startup file, like this present
startup.py, that just imports the app object. You can then just specify
startup:app in the Uvicorn/Gunicorn command.

迁移说明：
- 原 Flask 应用使用 startup:app 作为 Gunicorn 的入口点
- FastAPI 同样可以使用此模式，只需确保导入的是 FastAPI 应用实例
- 启动命令：gunicorn startup:app -w 4 -k uvicorn.workers.UvicornWorker
- 或者直接使用 uvicorn：uvicorn startup:app --host 0.0.0.0 --port 5000
"""

from hello_app.webapp import app
