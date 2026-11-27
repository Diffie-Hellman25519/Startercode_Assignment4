"""Binds every scenario in the booking feature file to the pytest test suite."""

from pytest_bdd import scenarios

scenarios("features/booking.feature")
