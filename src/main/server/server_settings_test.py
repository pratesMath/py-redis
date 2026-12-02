from unittest.mock import Mock

from src.http_types.http_response import HttpResponse
from src.main.routes import products_routes
from src.main.server.server_settings import create_app
from src.models.postgresql.connection import PostgresConnectionHandler
from src.models.redis.connection import RedisConnectionHandler


def test_routes_receive_connections_from_app(monkeypatch):
    redis_connection = object()
    postgresql_connection = object()

    monkeypatch.setattr(
        RedisConnectionHandler,
        "connect",
        lambda self: redis_connection,
    )
    monkeypatch.setattr(
        PostgresConnectionHandler,
        "connect",
        lambda self: postgresql_connection,
    )

    app = create_app()

    product_creator = Mock()
    product_creator.create.return_value = HttpResponse(body={"created": True}, status_code=201)
    creator_composer = Mock(return_value=product_creator)
    monkeypatch.setattr(products_routes, "product_creator_composer", creator_composer)

    product_finder = Mock()
    product_finder.find_by_name.return_value = HttpResponse(body={"found": True}, status_code=200)
    finder_composer = Mock(return_value=product_finder)
    monkeypatch.setattr(products_routes, "product_finder_composer", finder_composer)

    client = app.test_client()
    create_response = client.post("/products", json={})
    find_response = client.get("/products/example")

    assert create_response.status_code == 201
    assert create_response.json == {"created": True}
    creator_composer.assert_called_once_with(redis_connection, postgresql_connection)

    assert find_response.status_code == 200
    assert find_response.json == {"found": True}
    finder_composer.assert_called_once_with(redis_connection, postgresql_connection)
