from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from app.routes import login
from app.routes import client

templates = Jinja2Templates(directory="templates")

app = FastAPI(
    title="CRM API",
    description="API for client management, service orders, and billing.",
    version="1.0.0",
)

app.mount("/static", StaticFiles(directory="static"), name="static")
app.include_router(client.router)
app.include_router(client.front_router)
app.include_router(login.router)

@app.get("/health")
async def root():
    return {"status": "OK"}


@app.get("/", response_class=HTMLResponse)
async def dashboard(request: Request):
    html_content = templates.TemplateResponse("index.html", {"request": request, "version": "1.0.0"}).body.decode("utf-8")
    return HTMLResponse(content=html_content, status_code=200)