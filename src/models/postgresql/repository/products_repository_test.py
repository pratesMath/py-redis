import pytest
from src.models.postgresql.connection import PostgresConnectionHandler
from .products_repository import ProductsRepository


conn_handle = PostgresConnectionHandler()
conn = conn_handle.connect()


# @pytest.mark.skip(reason="db integration test")
def test_insert_product():
    repo = ProductsRepository(conn)

    name = "some product 1"
    price = 12.34
    quantity = 8

    repo.insert_product(name, price, quantity)


# @pytest.mark.skip(reason="db integration test")
def test_find_product():
    repo = ProductsRepository(conn)

    name = "some product 1"
    response = repo.find_product_by_name(name)
    print(response)
    print(type(response))
