from fastapi import FastAPI
from fastapi.responses import HTMLResponse

from app.routes import client

app = FastAPI(
    title="CRM API",
    description="API for client management, service orders, and billing.",
    version="1.0.0",
)

app.include_router(client.router)


@app.get("/")
async def root():
    return {"message": "Welcome to the CRM API!"}


@app.get("/dashboard", response_class=HTMLResponse)
async def dashboard():
    html_content = """
    <html>
        <head>
            <title>CRM Dashboard</title>
        </head>
        <body>
            <h1>CRM Dashboard</h1>
            <p>Welcome to the CRM Dashboard! Here you can manage clients, service orders, and billing.</p>
        </body>
    </html>
    """
    return HTMLResponse(content=html_content, status_code=200)
