from sqlalchemy.orm import declarative_base


from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker
import os

BaseModel = declarative_base()

DATABASE_URL = f"postgresql+psycopg2://yoana:{os.getenv('DB_PASSWORD')}@localhost:5432/music"

BaseModel = declarative_base()
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(bind=engine)
