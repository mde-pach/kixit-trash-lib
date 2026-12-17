"""Throwaway library."""

import pydantic


class Point(pydantic.BaseModel):
    x: int
    y: int


def add(a: Point, b: Point) -> Point:
    return Point(x=a.x + b.x, y=a.y + b.y)


def main() -> None:
    print(add(Point(x=1, y=2), Point(x=3, y=4)))
