import os
from sqlalchemy import create_engine

# Where the database lives. Read from an environment variable if set; the default is our local Docker Postgres.
DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql+psycopg://hireflow:hireflow@localhost:5432/hireflow",
)

engine = create_engine(DATABASE_URL, pool_pre_ping=True)