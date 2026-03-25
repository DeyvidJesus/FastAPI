from typing import Annotated
from fastapi import APIRouter, Depends, HTTPException
from app.dependencies import get_client_repository
from app.db.client_repository import ClientRepository

from app.models.client import Client, ClientCreateUpdate

router = APIRouter(
    prefix="/clients",
)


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
