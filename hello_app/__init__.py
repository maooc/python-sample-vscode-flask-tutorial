from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from starlette.routing import Route
import os

base_dir = os.path.dirname(os.path.abspath(__file__))

app = FastAPI(title="Hello App", version="1.0.0")

app.mount("/static", StaticFiles(directory=os.path.join(base_dir, "static")), name="static")

templates = Jinja2Templates(directory=os.path.join(base_dir, "templates"))

def url_for(name: str, **kwargs):
    if name == "static":
        return f"/static/{kwargs.get('filename', '')}"
    for route in app.routes:
        if isinstance(route, Route) and route.name == name:
            return route.path
    return f"/{name}/"

templates.env.globals["url_for"] = url_for

from . import views
