from hypothesis import given
from hypothesis import strategies as st

from trashlib import Point, add


@given(st.integers(), st.integers(), st.integers(), st.integers())
def test_add(a: int, b: int, c: int, d: int) -> None:
    assert add(Point(x=a, y=b), Point(x=c, y=d)) == Point(x=a + c, y=b + d)
