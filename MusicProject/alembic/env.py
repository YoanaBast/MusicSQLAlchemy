import os
from logging.config import fileConfig

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from alembic import context

from MusicProject.db import BaseModel
from musicApp.models import Album, Song
from MusicProject.db import DATABASE_URL

# Alembic Config object
config = context.config
fileConfig(config.config_file_name)

# Build URL from environment


# SQLAlchemy setup
engine = create_engine(DATABASE_URL)
Session = sessionmaker(bind=engine)
session = Session()

# Example model (define your real models here or import them)
# class User(BaseModel):
#     __tablename__ = "user"
#     id = Column(Integer, primary_key=True)
#     name = Column(String(50))

# Alembic target metadata
target_metadata = BaseModel.metadata

def run_migrations_offline():
    context.configure(
        url=DATABASE_URL,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
    )
    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online():
    connectable = create_engine(DATABASE_URL)
    with connectable.connect() as connection:
        context.configure(connection=connection, target_metadata=target_metadata)
        with context.begin_transaction():
            context.run_migrations()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
