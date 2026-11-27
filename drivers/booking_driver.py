"""Application Driver for the movie ticket booking system.

The driver is the single seam between the acceptance tests and the domain
model. Steps speak in business language ("a customer aged 25 books 2
tickets") and the driver translates that into the constructor and method
calls of ``Movie``, ``Customer`` and ``BookingSystem``. Steps therefore never
import the domain classes and stay unchanged if the domain is refactored.
"""

from movie_booking.booking_system import BookingSystem
from movie_booking.customer import Customer
from movie_booking.movie import Movie


class BookingDriver:
    def __init__(self):
        self.reset()

    def reset(self):
        """Return the driver to a clean state for a new scenario."""
        self.system = BookingSystem()
        self.movie = None
        self.customer = None
        self.last_result = None

    def create_movie(self, title, seats):
        self.movie = Movie(title, seats)
        return self.movie

    def create_customer(self, name, age):
        self.customer = Customer(name, age)
        return self.customer

    def book_tickets(self, count):
        self.last_result = self.system.book_ticket(self.customer, self.movie, count)
        return self.last_result

    @property
    def available_seats(self):
        return self.movie.available_seats

    @property
    def booking_succeeded(self):
        return bool(self.last_result and self.last_result["success"])

    @property
    def message(self):
        return self.last_result["message"] if self.last_result else ""
