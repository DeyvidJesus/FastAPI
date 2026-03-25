from fastapi import APIRouter, HTTPException, Form
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from fastapi.requests import Request

router = APIRouter(
    prefix="/login",
)

templates = Jinja2Templates(directory="templates")


@router.get("/", response_class=HTMLResponse)
async def login_page(request: Request):
    return templates.TemplateResponse("login.html", {"request": request})


@router.post("/", response_class=HTMLResponse)
async def login(request: Request, email: str = Form(...), password: str = Form(...)):
    if email == "admin@crm.com.br" and password == "admin123":
        response = RedirectResponse(url="/clients", status_code=303)
        response.set_cookie(key="session_token", value="token-session", httponly=True)
        return response

    return templates.TemplateResponse(
        "login.html",
        {
            "request": request,
            "email": email,
            "password": password,
            "error": "Invalid email or password",
        },
    )
