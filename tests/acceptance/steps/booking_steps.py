"""Step definitions for the movie ticket booking acceptance scenarios.

Every step talks to the Application Driver only; no step imports the domain
classes or asserts on their internals.
"""

from pytest_bdd import given, parsers, then, when


@given(parsers.parse('a movie "{title}" with {seats:d} available seats'))
def a_movie_with_available_seats(driver, title, seats):
    driver.create_movie(title, seats)


@given(parsers.parse("a customer aged {age:d}"))
def a_customer_aged(driver, age):
    driver.create_customer("Test Customer", age)


@when(parsers.parse("the customer books {count:d} ticket"))
def the_customer_books_one_ticket(driver, count):
    driver.book_tickets(count)


@when(parsers.parse("the customer books {count:d} tickets"))
def the_customer_books_tickets(driver, count):
    driver.book_tickets(count)


@then("the booking is successful")
def the_booking_is_successful(driver):
    assert driver.booking_succeeded, (
        f"expected the booking to succeed, but it failed with: {driver.message!r}"
    )


@then(parsers.parse('the booking fails with the message "{message}"'))
def the_booking_fails_with_message(driver, message):
    assert not driver.booking_succeeded, "expected the booking to fail, but it succeeded"
    assert driver.message == message, (
        f"expected message {message!r}, got {driver.message!r}"
    )


@then(parsers.parse("{seats:d} seat remains available"))
def seats_remaining_singular(driver, seats):
    assert driver.available_seats == seats, (
        f"expected {seats} seat(s) available, found {driver.available_seats}"
    )


@then(parsers.parse("{seats:d} seats remain available"))
def seats_remaining_plural(driver, seats):
    assert driver.available_seats == seats, (
        f"expected {seats} seat(s) available, found {driver.available_seats}"
    )
