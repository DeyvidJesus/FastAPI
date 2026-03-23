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
            return [Client(id_=row[0], name=row[1], email=row[2], phone=row[3]) for row in rows]

    async def get_client_by_id(self, client_id: int) -> Client | None:
        with self.db.connect() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT id, name, email, phone FROM clients WHERE id = ?", (client_id,))
            row = cursor.fetchone()
            if row:
                return Client(id_=row[0], name=row[1], email=row[2], phone=row[3])
            return None