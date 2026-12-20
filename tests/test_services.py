"""Each way of getting a service. The tests carry no mark: they inherit it from the fixtures."""

import pg8000.native
import redis
import sqlalchemy
from testcontainers.postgres import PostgresContainer

import svclib


def test_declared_service(declared_pg: pg8000.native.Connection) -> None:
    assert declared_pg.run("select 1") == [[1]]


def test_compose_service(cache: redis.Redis) -> None:
    cache.set("os", svclib.platform())
    assert cache.get("os") == svclib.platform().encode()


def test_compose_bind_mount(compose_pg: pg8000.native.Connection) -> None:
    assert compose_pg.run("select v from seeded") == [["from-the-repo"]]


def test_testcontainers(pg_container: PostgresContainer) -> None:
    with sqlalchemy.create_engine(pg_container.get_connection_url()).connect() as db:
        assert db.execute(sqlalchemy.text("select 1")).scalar() == 1


def test_testcontainers_bind_mount(seeded_container: PostgresContainer) -> None:
    with sqlalchemy.create_engine(
        seeded_container.get_connection_url()
    ).connect() as db:
        assert (
            db.execute(sqlalchemy.text("select v from seeded")).scalar()
            == "from-the-repo"
        )
