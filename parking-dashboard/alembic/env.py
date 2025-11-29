from logging.config import fileConfig

# Ovo govori Alembic-u da koristi tvoje SQLAlchemy modele za generisanje migracija.
from app.model import Base  # putanja do tvog models.py

from sqlalchemy import engine_from_config
from sqlalchemy import pool  # SQLAlchemy is a SQL toolkit and ORM for Python.

from alembic import context  # Alembic is a database migration tool for SQLAlchemy.
# context is the main object used in Alembic env.py scripts to manage migrations.

# this is the Alembic Config object, which provides
# access to the values within the .ini file in use.
config = context.config

# Interpret the config file for Python logging.
# This line sets up loggers basically.
if config.config_file_name is not None:
    fileConfig(config.config_file_name)


target_metadata = Base.metadata  # It tells Alembic where your models' metadata is
# so it can compare the database schema and generate migrations.

print("📦 Alembic vidi sledeće tabele:")
print(Base.metadata.tables.keys())


def run_migrations_offline() -> None:
    """Run migrations in 'offline' mode.

    This configures the context with just a URL
    and not an Engine, though an Engine is acceptable
    here as well.  By skipping the Engine creation
    we don't even need a DBAPI to be available.

    Calls to context.execute() here emit the given string to the
    script output.

    """
    url = config.get_main_option("sqlalchemy.url")
    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
    )

    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online() -> None:
    """Run migrations in 'online' mode.

    In this scenario we need to create an Engine
    and associate a connection with the context.

    """
    connectable = engine_from_config(
        config.get_section(config.config_ini_section, {}),
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )

    with connectable.connect() as connection:
        context.configure(
            connection=connection, target_metadata=target_metadata
        )

        with context.begin_transaction():
            context.run_migrations()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
