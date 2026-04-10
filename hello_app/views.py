from datetime import datetime
from fastapi import Request
from fastapi.responses import JSONResponse, FileResponse
import os
from . import app, templates

# 基础目录路径，用于定位静态文件
base_dir = os.path.dirname(os.path.abspath(__file__))


@app.get("/")
async def home(request: Request):
    """
    首页路由
    迁移说明：Flask 的 render_template 被替换为 FastAPI 的 TemplateResponse
    需要显式传递 request 对象，这是 FastAPI 模板渲染的要求
    """
    return templates.TemplateResponse("home.html", {"request": request})


@app.get("/about/")
async def about(request: Request):
    """
    关于页面路由
    使用 async/await 语法，充分利用 FastAPI 的异步处理能力
    对于简单的模板渲染，异步带来的性能提升有限，但保持一致的异步风格是最佳实践
    """
    return templates.TemplateResponse("about.html", {"request": request})


@app.get("/contact/")
async def contact(request: Request):
    """
    联系页面路由
    """
    return templates.TemplateResponse("contact.html", {"request": request})


@app.get("/hello/")
@app.get("/hello/{name}")
async def hello_there(request: Request, name: str = None):
    """
    问候页面路由，支持可选的 name 参数
    
    迁移说明：
    - Flask 使用 @app.route("/hello/<name>") 来定义可选参数
    - FastAPI 使用函数参数配合类型注解，更加 Pythonic
    - 默认值 None 使参数变为可选，与 Flask 的行为一致
    - 日期格式化逻辑保持不变，确保输出与原来完全一致
    """
    return templates.TemplateResponse(
        "hello_there.html",
        {
            "request": request,
            "name": name,
            "date": datetime.now()
        }
    )


@app.get("/api/data")
async def get_data():
    """
    API 数据端点，返回静态 JSON 文件内容
    
    迁移说明：
    - Flask 使用 app.send_static_file() 直接发送文件
    - FastAPI 中改用 FileResponse，功能等价但更灵活
    - 也可以直接读取并返回 JSON 内容，但 FileResponse 更高效（支持分块传输、缓存等）
    - 保持与原来相同的文件路径，确保客户端无需修改
    """
    file_path = os.path.join(base_dir, "static", "data.json")
    return FileResponse(file_path, media_type="application/json")
