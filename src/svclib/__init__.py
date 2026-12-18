"""A library whose only job is to need services in its tests."""

import sys


def platform() -> str:
    """Where the library itself runs."""
    return sys.platform
