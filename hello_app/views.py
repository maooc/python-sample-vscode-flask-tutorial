from datetime import datetime
from fastapi import Request
from fastapi.responses import FileResponse
import os
from . import app, templates

@app.get("/", include_in_schema=False, name="home")
async def home(request: Request):
    return templates.TemplateResponse("home.html", {"request": request})

@app.get("/about/", include_in_schema=False, name="about")
async def about(request: Request):
    return templates.TemplateResponse("about.html", {"request": request})

@app.get("/contact/", include_in_schema=False, name="contact")
async def contact(request: Request):
    return templates.TemplateResponse("contact.html", {"request": request})

@app.get("/hello/", include_in_schema=False, name="hello_there")
@app.get("/hello/{name}", include_in_schema=False, name="hello_there")
async def hello_there(request: Request, name: str = None):
    return templates.TemplateResponse(
        "hello_there.html",
        {"request": request, "name": name, "date": datetime.now()}
    )

@app.get("/api/data", name="get_data")
async def get_data():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    return FileResponse(os.path.join(base_dir, "static", "data.json"))
