from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

app = FastAPI(title="Flask to FastAPI Migration")

app.mount("/static", StaticFiles(directory=BASE_DIR / "static"), name="static")

templates = Jinja2Templates(directory=BASE_DIR / "templates")

def url_for(name: str, **kwargs) -> str:
    route_map = {
        "home": "/",
        "about": "/about/",
        "contact": "/contact/",
        "hello_there": "/hello/",
    }
    if name == "static":
        filename = kwargs.get("filename", "")
        return f"/static/{filename}"
    return route_map.get(name, "/")

templates.env.globals["url_for"] = url_for
