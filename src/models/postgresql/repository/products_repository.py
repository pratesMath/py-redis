from psycopg import Connection as PsycopgConnection
from .interfaces.products_repository import ProductsRepositoryInterface


class ProductsRepository(ProductsRepositoryInterface):
    def __init__(self, conn: PsycopgConnection) -> None:
        self.__conn = conn

    def find_product_by_name(self, product_name: str) -> tuple | None:
        with self.__conn.cursor() as cursor:
            cursor.execute(
                'SELECT id, name, price, quantity FROM products WHERE name = %s',
                (product_name,)
            )
            return cursor.fetchone()

    def insert_product(self, name: str, price: float, quantity: int) -> None:
        with self.__conn.cursor() as cursor:
            cursor.execute(
                '''
                INSERT INTO products (name, price, quantity)
                VALUES (%s, %s, %s)
                ''',
                (name, price, quantity,)
            )
        self.__conn.commit()
