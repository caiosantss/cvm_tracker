from sqlalchemy import create_engine, Connection

class DatabaseConnection:
    def __init__(self):
        self._engine = create_engine('sqlite://')
        self._conn = self._engine.connect()

    def connect(self)-> Connection:
        return self._conn
    
    def close(self) -> None:
        self._conn.close()


