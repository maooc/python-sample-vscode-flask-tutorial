from datetime import datetime
from fastapi import Request
from fastapi.responses import FileResponse
from pathlib import Path
from . import app, templates, BASE_DIR

@app.get("/")
async def home(request: Request):
    return templates.TemplateResponse("home.html", {"request": request})

@app.get("/about/")
async def about(request: Request):
    return templates.TemplateResponse("about.html", {"request": request})

@app.get("/contact/")
async def contact(request: Request):
    return templates.TemplateResponse("contact.html", {"request": request})

@app.get("/hello/")
@app.get("/hello/{name}")
async def hello_there(request: Request, name: str = None):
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
    return FileResponse(BASE_DIR / "static" / "data.json")
