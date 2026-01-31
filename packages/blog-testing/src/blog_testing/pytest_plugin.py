import os

import pytest
from blog_core.database.models import Base
from elefast import Database, DatabaseServer, docker


@pytest.fixture(scope="session")
def db_server() -> DatabaseServer:
    explicit_url = os.getenv("TESTING_DB_URL")
    db_url = explicit_url if explicit_url else docker.postgres("psycopg")
    server = DatabaseServer(db_url, metadata=Base.metadata)
    server.ensure_is_ready()
    return server


@pytest.fixture
def db(db_server: DatabaseServer, monkeypatch: pytest.MonkeyPatch):
    with db_server.create_database() as database:
        monkeypatch.setenv("DB_URL", database.url.render_as_string(hide_password=False))
        yield database


@pytest.fixture
def db_connection(db: Database):
    with db.engine.begin() as connection:
        yield connection


@pytest.fixture
def db_session(db: Database):
    with db.session() as session:
        yield session
