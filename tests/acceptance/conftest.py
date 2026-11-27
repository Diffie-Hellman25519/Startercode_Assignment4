import pytest

from drivers.booking_driver import BookingDriver


@pytest.fixture
def driver():
    """A fresh Application Driver per scenario, so scenarios never leak state."""
    return BookingDriver()
