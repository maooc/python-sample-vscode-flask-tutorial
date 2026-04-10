from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from starlette.requests import Request
import os

# 创建 FastAPI 应用实例
# 使用与 Flask 类似的配置方式，但利用 FastAPI 的原生异步支持和自动 API 文档功能
app = FastAPI(title="Hello App", version="1.0.0")

# 获取当前目录路径，用于配置静态文件和模板
base_dir = os.path.dirname(os.path.abspath(__file__))

# 配置静态文件服务
# FastAPI 使用 StaticFiles 挂载来处理静态文件，与 Flask 的 static_folder 配置不同
# 这里将 /static 路径映射到本地的 static 目录
app.mount("/static", StaticFiles(directory=os.path.join(base_dir, "static")), name="static")

# 配置 Jinja2 模板引擎
# FastAPI 通过 Jinja2Templates 类来支持模板渲染，与 Flask 的 render_template 类似
# 但需要在每个路由中显式传递 request 对象，这是 FastAPI 的设计选择
# 这样做的好处是模板可以访问请求相关的信息（如 headers、query params 等）
templates = Jinja2Templates(directory=os.path.join(base_dir, "templates"))


# 路由名称到路径的映射表
# 用于兼容 Flask 的 url_for 函数行为
ROUTE_MAP = {
    "home": "/",
    "about": "/about/",
    "contact": "/contact/",
    "hello_there": "/hello/",
}


def url_for(__name: str, **path_params) -> str:
    """
    兼容 Flask 的 url_for 函数，用于在模板中生成 URL
    
    迁移说明：
    - Flask 内置了 url_for 函数，FastAPI 需要手动实现
    - 这个实现处理两种场景：
      1. 静态文件：url_for('static', filename='site.css') -> /static/site.css
      2. 路由端点：url_for('home') -> /, url_for('about') -> /about/ 等
    - 使用路由映射表来保持与 Flask 相同的行为
    - 参数 __name 使用双下划线前缀避免与 path_params 中的 'name' 冲突
    """
    if __name == "static":
        # 静态文件 URL
        filename = path_params.get("filename", "")
        return f"/static/{filename}"
    
    # 从路由映射表中获取路径
    if __name in ROUTE_MAP:
        base_path = ROUTE_MAP[__name]
        # 处理路径参数（如 hello_there 的 name 参数）
        if __name == "hello_there" and "name" in path_params:
            return f"{base_path}{path_params['name']}"
        return base_path
    
    # 兜底：返回根路径
    return "/"


# 将 url_for 注册为 Jinja2 全局函数
templates.env.globals["url_for"] = url_for
