import os

APP_NAME = os.getenv("APP_NAME", "dg-api")
APP_ENV = os.getenv("APP_ENV", "local")

# In local dev, docker-compose will provide this
DATABASE_URL = os.getenv("DATABASE_URL", "postgresql+psycopg2://dg:dg@db:5432/dg_api")
