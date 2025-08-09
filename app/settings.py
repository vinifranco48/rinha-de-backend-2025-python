import os
from pydantic import BaseSettings

class Settings(BaseSettings):
    PROCESSOR_DEFAULT_URL: str = "http://payment-processor-default:8080"
    PROCESSOR_FALLBACK_URL: str = "http://payment-processor-fallback:8080"


    REDIS_HOST: str = "redis"
    REDIS_PORT: int = 6379

    WORKER_CONCURRENCY: int = 15
    QUEUE_NAME: str = "payment-queue"

settings = Settings()


