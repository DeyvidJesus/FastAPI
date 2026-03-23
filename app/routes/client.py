from fastapi import APIRouter

from app.models.client import Client

router = APIRouter(
    prefix="/clients",
)

CLIENTS_LIST = [
    Client(id_=1, name="John Doe", email="john.doe@example.com", phone="123-456-7890"),
    Client(
        id_=2,
        name="Jane Smith",
        email="jane.smith@example.com",
        phone="987-654-3210",
    ),
]


@router.get("/", response_model=list[Client])
async def get_clients():
    return CLIENTS_LIST


@router.get("/{client_id}", response_model=Client | dict)
async def get_client(client_id: int):
    for client in CLIENTS_LIST:
        if client.id_ == client_id:
            return client
    return {"error": "Client not found"}
