"""Each way of getting a service, used from the OS the library runs on."""

import sys
from pathlib import Path

import pg8000.native
import pytest
import redis
import sqlalchemy
from testcontainers.postgres import PostgresContainer

import svclib


def test_declared_service() -> None:
    db = pg8000.native.Connection(
        "postgres", password="pw", host="localhost", port=5432
    )
    assert db.run("select 1") == [[1]]


def test_compose_service() -> None:
    cache = redis.Redis(port=6379)
    cache.set("os", svclib.platform())
    assert cache.get("os") == svclib.platform().encode()


def test_compose_bind_mount() -> None:
    db = pg8000.native.Connection(
        "postgres", password="pw", host="localhost", port=5433
    )
    assert db.run("select v from seeded") == [["from-the-repo"]]


def test_testcontainers() -> None:
    with (
        PostgresContainer("postgres:17") as pg,
        sqlalchemy.create_engine(pg.get_connection_url()).connect() as db,
    ):
        assert db.execute(sqlalchemy.text("select 1")).scalar() == 1


@pytest.mark.xfail(
    sys.platform == "win32",
    strict=True,
    reason="the Linux engine in WSL rejects the D:\\ path the Docker SDK sends",
)
def test_testcontainers_bind_mount() -> None:
    init = Path(__file__).parent.parent / "db" / "init.sql"
    pg = PostgresContainer("postgres:17").with_volume_mapping(
        str(init.resolve()), "/docker-entrypoint-initdb.d/init.sql", "ro"
    )
    with pg, sqlalchemy.create_engine(pg.get_connection_url()).connect() as db:
        assert (
            db.execute(sqlalchemy.text("select v from seeded")).scalar()
            == "from-the-repo"
        )
