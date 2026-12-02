from psycopg import Connection
from redis import Redis
from src.models.postgresql.repository.products_repository import ProductsRepository
from src.models.redis.repository.redis_repository import RedisRepository
from src.data.product_creator import ProductCreator


def product_creator_composer(redis_conn: Redis, postgresql_conn: Connection) -> ProductCreator:
    redis_repo = RedisRepository(redis_conn)
    products_repo = ProductsRepository(postgresql_conn)

    return ProductCreator(redis_repo, products_repo)
