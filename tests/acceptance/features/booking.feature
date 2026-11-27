Feature: Movie ticket booking
  The booking system sells cinema tickets while enforcing the five business
  rules of the Movie Ticket Booking System.

  Rule 1: A customer must be at least 13 years old.
  Rule 2: The requested ticket quantity must be greater than zero.
  Rule 3: A customer cannot book more tickets than there are available seats.
  Rule 4: A successful booking reduces the number of available seats.
  Rule 5: A sold-out movie cannot accept additional bookings.

  Scenario: Successful booking reduces available seats
    Given a movie "The Batman" with 20 available seats
    And a customer aged 25
    When the customer books 2 tickets
    Then the booking is successful
    And 18 seats remain available

  Scenario: Booking exactly the remaining seats is allowed
    Given a movie "Dune" with 5 available seats
    And a customer aged 30
    When the customer books 5 tickets
    Then the booking is successful
    And 0 seats remain available

  Scenario: A customer who is exactly 13 years old may book
    Given a movie "Dune" with 10 available seats
    And a customer aged 13
    When the customer books 2 tickets
    Then the booking is successful
    And 8 seats remain available

  Scenario: A single ticket leaves the remaining seats on sale
    Given a movie "Oppenheimer" with 20 available seats
    And a customer aged 40
    When the customer books 1 ticket
    Then the booking is successful
    And 19 seats remain available

  Scenario: A customer younger than 13 cannot book
    Given a movie "The Batman" with 20 available seats
    And a customer aged 12
    When the customer books 2 tickets
    Then the booking fails with the message "Customer does not meet age requirement"
    And 20 seats remain available

  Scenario: A booking of zero tickets is rejected
    Given a movie "The Batman" with 20 available seats
    And a customer aged 25
    When the customer books 0 tickets
    Then the booking fails with the message "Invalid ticket quantity"
    And 20 seats remain available

  Scenario: A booking of a negative ticket quantity is rejected
    Given a movie "The Batman" with 20 available seats
    And a customer aged 25
    When the customer books -3 tickets
    Then the booking fails with the message "Invalid ticket quantity"
    And 20 seats remain available

  Scenario: A booking larger than the available seats is rejected
    Given a movie "The Batman" with 20 available seats
    And a customer aged 25
    When the customer books 30 tickets
    Then the booking fails with the message "Not enough seats available"
    And 20 seats remain available

  Scenario: A sold-out movie rejects further bookings
    Given a movie "The Batman" with 0 available seats
    And a customer aged 25
    When the customer books 2 tickets
    Then the booking fails with the message "Movie sold out"
    And 0 seats remain available
