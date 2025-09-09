from sqlalchemy import create_engine
from sqlalchemy.orm import  sessionmaker
from sqlalchemy.ext.declarative import declarative_base
import os

URL_DATABASE = os.getenv(
    "DATABASE_URL",
    "postgresql+psycopg2://appuser:supersecret@localhost:5432/appdb",
)
engine = create_engine(URL_DATABASE)

SessionLocal = sessionmaker(autoflush=False,bind=engine)

Base =declarative_base()