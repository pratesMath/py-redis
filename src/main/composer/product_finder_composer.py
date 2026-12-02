from src.main.server.server_settings import redis_connection_handle, postgresql_connection_handle
from src.models.postgresql.repository.products_repository import ProductsRepository
from src.models.redis.repository.redis_repository import RedisRepository
from src.data.product_finder import ProductFinder


def product_finder_composer():
    redis_conn = redis_connection_handle.get_connection()
    postgresql_conn = postgresql_connection_handle.get_connection()

    redis_repo = RedisRepository(redis_conn)
    products_repo = ProductsRepository(postgresql_conn)

    return ProductFinder(redis_repo, products_repo)
