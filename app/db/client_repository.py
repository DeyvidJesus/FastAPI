from fastapi import HTTPException

from app.db.local import LocalDatabase
from app.models.client import Client


class ClientRepository:
    def __init__(self, db: LocalDatabase):
        self.db = db

    async def get_all_clients(self) -> list[Client]:
        with self.db.connect() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT id, name, email, phone FROM clients")
            rows = cursor.fetchall()

            return [
                Client(id_=row[0], name=row[1], email=row[2], phone=row[3])
                for row in rows
            ]

    async def get_client_by_id(self, client_id: int) -> Client:
        with self.db.connect() as conn:
            cursor = conn.cursor()
            cursor.execute(
                "SELECT id, name, email, phone FROM clients WHERE id = ?", (client_id,)
            )
            row = cursor.fetchone()
            if row:
                return Client(id_=row[0], name=row[1], email=row[2], phone=row[3])
            raise HTTPException(status_code=404, detail="Client not found")

    async def create_client(self, name: str, email: str, phone: str) -> Client:
        with self.db.connect() as conn:
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO clients (name, email, phone) VALUES (?, ?, ?)",
                (name, email, phone),
            )
            conn.commit()
            client_id = cursor.lastrowid

            if isinstance(client_id, int):
                return Client(id_=client_id, name=name, email=email, phone=phone)
            raise HTTPException(status_code=500, detail="Failed to create client")

    async def update_client(
        self, client_id: int, name: str, email: str, phone: str
    ) -> Client:
        with self.db.connect() as conn:
            cursor = conn.cursor()
            cursor.execute(
                "UPDATE clients SET name = ?, email = ?, phone = ? WHERE id = ?",
                (name, email, phone, client_id),
            )
            conn.commit()

            if cursor.rowcount > 0:
                return Client(id_=client_id, name=name, email=email, phone=phone)
            raise HTTPException(status_code=404, detail="Client not found")

    async def delete_client(self, client_id: int) -> bool:
        with self.db.connect() as conn:
            cursor = conn.cursor()
            cursor.execute("DELETE FROM clients WHERE id = ?", (client_id,))
            conn.commit()

            if cursor.rowcount > 0:
                return True
            raise HTTPException(status_code=404, detail="Client not found")
