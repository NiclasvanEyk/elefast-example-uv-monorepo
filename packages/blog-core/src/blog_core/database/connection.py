from collections.abc import Callable
from os import getenv

from sqlalchemy import Engine, create_engine, NullPool
from sqlalchemy.orm import Session, sessionmaker


def get_engine() -> Engine:
    db_url = getenv("DB_URL", "postgresql+psycopg://postgres:elefast@127.0.0.1")
    # NOTE: Nullpool prevents the app from creating stray engines & connection
    #       pools during tests. Also a connection pool is not that useful in the
    #       context of a CLI.
    return create_engine(db_url, poolclass=NullPool)


def get_session_factory(engine: Engine | None = None) -> Callable[[], Session]:
    return sessionmaker(bind=engine or get_engine())


def get_session(session_factory: Callable[[], Session] | None = None) -> Session:
    return session_factory() if session_factory else get_session_factory()()
