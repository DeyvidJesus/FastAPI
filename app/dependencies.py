from typing import Annotated
from fastapi import Depends

from app.db.local import LocalDatabase
from app.db.client_repository import ClientRepository

database = LocalDatabase()


def get_database() -> LocalDatabase:
    return database


def get_client_repository(
    local_database: Annotated[LocalDatabase, Depends(get_database)],
) -> ClientRepository:
    return ClientRepository(local_database)
