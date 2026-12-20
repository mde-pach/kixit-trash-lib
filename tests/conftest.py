"""The services the tests need, as fixtures. Each carries the mark, so every test that uses one
inherits it (pytest-fixturised-marker): off Linux, where CI starts no services, they skip."""

import sys
from collections.abc import Iterator
from pathlib import Path

import pg8000.native
import pytest
import redis
from testcontainers.postgres import PostgresContainer

needs_services = pytest.mark.skipif(
    sys.platform != "linux", reason="services run on Linux runners only"
)


@needs_services
@pytest.fixture
def declared_pg() -> pg8000.native.Connection:
    return pg8000.native.Connection(
        "postgres", password="pw", host="localhost", port=5432
    )


@needs_services
@pytest.fixture
def compose_pg() -> pg8000.native.Connection:
    return pg8000.native.Connection(
        "postgres", password="pw", host="localhost", port=5433
    )


@needs_services
@pytest.fixture
def cache() -> redis.Redis:
    return redis.Redis(port=6379)


@needs_services
@pytest.fixture
def pg_container() -> Iterator[PostgresContainer]:
    with PostgresContainer("postgres:17") as pg:
        yield pg


@needs_services
@pytest.fixture
def seeded_container() -> Iterator[PostgresContainer]:
    init = Path(__file__).parent.parent / "db" / "init.sql"
    pg = PostgresContainer("postgres:17").with_volume_mapping(
        str(init.resolve()), "/docker-entrypoint-initdb.d/init.sql", "ro"
    )
    with pg:
        yield pg
