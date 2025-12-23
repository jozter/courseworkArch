from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    # Redis
    redis_host: str = "redis"
    redis_port: int = 6379

    # RabbitMQ
    rabbit_host: str = "rabbitmq"
    rabbit_port: int = 5672
    rabbit_user: str = "guest"
    rabbit_pass: str = "guest"
    rabbit_queue: str = "order_events"

    # DB (простая SQLite в файле внутри контейнера)
    sqlite_path: str = "/data/app.db"

settings = Settings()
