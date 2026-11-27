from movie_booking.movie import Movie
from movie_booking.customer import Customer
from movie_booking.booking_system import BookingSystem

def test_successful_booking():
    res=BookingSystem().book_ticket(Customer('John Oldenough',25),Movie('Superbad',18),2)
    assert res['success']

def test_underage_customer():
    res=BookingSystem().book_ticket(Customer('McLovin',12),Movie('Superbad',18),1)
    assert not res['success']
