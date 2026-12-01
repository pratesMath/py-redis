import psycopg
from psycopg import Connection


class PostgresConnectionHandler:
    def __init__(self) -> None:
        self.__conn_str = 'postgresql://postgres:docker@localhost:5432/py_db'
        self.__conn: Connection | None = None

    def connect(self) -> Connection:

        pg_conn = psycopg.connect(self.__conn_str)
        self.__conn = pg_conn
        return pg_conn

    def get_connection(self) -> Connection | None:
        return self.__conn

    def close(self) -> None:
        if self.__conn and not self.__conn.closed:
            self.__conn.close()
