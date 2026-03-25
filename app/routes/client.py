from typing import Annotated
from fastapi import APIRouter, Depends, HTTPException
from app.dependencies import get_client_repository
from app.db.client_repository import ClientRepository
from fastapi.requests import Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

from app.models.client import Client, ClientCreateUpdate

router = APIRouter(
    prefix="/api/v1/clients",
)

front_router = APIRouter(
    prefix="/clients",
)

templates = Jinja2Templates(directory="templates")


@router.get("/", response_model=list[Client], status_code=200)
async def get_all_clients(
    client_repository: Annotated[ClientRepository, Depends(get_client_repository)],
):
    return await client_repository.get_all_clients()


@router.get("/{client_id}", response_model=Client | None, status_code=200)
async def get_client_by_id(
    client_repository: Annotated[ClientRepository, Depends(get_client_repository)],
    client_id: int,
):
    client = await client_repository.get_client_by_id(client_id)
    if client:
        return client
    raise HTTPException(status_code=404, detail="Client not found")


@router.post("/", response_model=Client)
async def create_client(
    client_repository: Annotated[ClientRepository, Depends(get_client_repository)],
    Client: ClientCreateUpdate,
):
    return await client_repository.create_client(Client.name, Client.email, Client.phone)


@router.put("/{client_id}", response_model=Client, status_code=200)
async def update_client(
    client_repository: Annotated[ClientRepository, Depends(get_client_repository)],
    client_id: int,
    Client: ClientCreateUpdate,
):
    return await client_repository.update_client(client_id, Client.name, Client.email, Client.phone)


@router.delete("/{client_id}", response_model=bool)
async def delete_client(
    client_repository: Annotated[ClientRepository, Depends(get_client_repository)],
    client_id: int,
):
    return await client_repository.delete_client(client_id)


@front_router.get("/", response_class=HTMLResponse, status_code=200)
async def list_clients_page(
    request: Request,
    client_repository: Annotated[ClientRepository, Depends(get_client_repository)],
):
    clients = await client_repository.get_all_clients()
    return templates.TemplateResponse("clients.html", {"request": request, "clients": clients, "version": "1.0.0"})

@front_router.get("/new", response_class=HTMLResponse, status_code=200)
async def create_client_page(
    request: Request,
):
    return templates.TemplateResponse("clients-form.html", {"request": request})

@front_router.get("/{client_id}", response_class=HTMLResponse, status_code=200)
async def update_client_page(
    request: Request,
    client_id: int,
    client_repository: Annotated[ClientRepository, Depends(get_client_repository)],
):
    client = await client_repository.get_client_by_id(client_id)
    if not client:
        raise HTTPException(status_code=404, detail="Client not found")
    return templates.TemplateResponse("clients-form.html", {"request": request, "client": client, "version": "1.0.0"})
