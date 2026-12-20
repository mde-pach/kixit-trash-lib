import sys

import pytest


def pytest_collection_modifyitems(items: list[pytest.Item]) -> None:
    if sys.platform == "linux":
        return
    skip = pytest.mark.skip(reason="services run on Linux runners only")
    for item in items:
        if "docker" in item.keywords:
            item.add_marker(skip)
