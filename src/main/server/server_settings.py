from flask import Flask
from src.models.postgresql.connection import PostgresConnectionHandler
from src.models.redis.connection import RedisConnectionHandler
from src.main.routes.products_routes import products_routes_bp


redis_connection_handle = RedisConnectionHandler()
postgresql_connection_handle = PostgresConnectionHandler()

redis_connection_handle.connect()
postgresql_connection_handle.connect()

app = Flask(__name__)

app.register_blueprint(products_routes_bp)
