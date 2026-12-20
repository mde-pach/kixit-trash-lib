"""Plain library behaviour: runs on every OS."""

import sys

import svclib


def test_platform_matches_the_runner() -> None:
    assert svclib.platform() == sys.platform
