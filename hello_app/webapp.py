# Entry point for the application.
import uvicorn
from . import app    # FastAPI application instance
from . import views  # Import routes

if __name__ == "__main__":
    uvicorn.run("hello_app.webapp:app", host="127.0.0.1", port=8000, reload=True)
