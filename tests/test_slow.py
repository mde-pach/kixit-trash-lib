import os
import time


def test_cpu_bound() -> None:
    """Busy loop for $SLOW seconds of CPU, to mimic a long test suite."""
    seconds = float(os.environ.get("SLOW", "0"))
    end = time.process_time() + seconds
    total = 0
    while time.process_time() < end:
        total += sum(range(1000))
    assert total >= 0
