from psycopg import Connection
from redis import Redis
from src.models.postgresql.repository.products_repository import ProductsRepository
from src.models.redis.repository.redis_repository import RedisRepository
from src.data.product_finder import ProductFinder


def product_finder_composer(redis_conn: Redis, postgresql_conn: Connection) -> ProductFinder:
    redis_repo = RedisRepository(redis_conn)
    products_repo = ProductsRepository(postgresql_conn)

    return ProductFinder(redis_repo, products_repo)
