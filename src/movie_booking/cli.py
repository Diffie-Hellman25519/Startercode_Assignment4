"""Command line entry point used to demonstrate the installed application."""

import argparse

from .booking_system import BookingSystem
from .customer import Customer
from .movie import Movie


def build_parser():
    parser = argparse.ArgumentParser(
        prog="movie-booking",
        description="Book movie tickets from the command line.",
    )
    parser.add_argument("--movie", default="Superbad", help="movie title")
    parser.add_argument("--seats", type=int, default=20, help="seats on offer")
    parser.add_argument("--name", default="John Oldenough", help="customer name")
    parser.add_argument("--age", type=int, default=25, help="customer age")
    parser.add_argument("--tickets", type=int, default=2, help="tickets to book")
    return parser


def main(argv=None):
    args = build_parser().parse_args(argv)

    movie = Movie(args.movie, args.seats)
    customer = Customer(args.name, args.age)
    result = BookingSystem().book_ticket(customer, movie, args.tickets)

    print(f"Movie:   {movie.title} ({args.seats} seats on offer)")
    print(f"Customer: {customer.name}, age {customer.age}")
    print(f"Tickets: {args.tickets}")
    print(f"Result:  {'SUCCESS' if result['success'] else 'FAILED'} - {result['message']}")
    print(f"Seats remaining: {movie.available_seats}")
    return 0 if result["success"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
