from flask import Flask
from src.models.postgresql.connection import PostgresConnectionHandler
from src.models.redis.connection import RedisConnectionHandler
from src.main.routes.products_routes import products_routes_bp


def create_app() -> Flask:
    app = Flask(__name__)

    redis_connection_handle = RedisConnectionHandler()
    postgresql_connection_handle = PostgresConnectionHandler()

    app.extensions["redis_connection"] = redis_connection_handle.connect()
    app.extensions["postgresql_connection"] = postgresql_connection_handle.connect()

    app.register_blueprint(products_routes_bp)

    return app
