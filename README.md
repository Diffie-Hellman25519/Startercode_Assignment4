# Movie Ticket Booking System

A small Python package that sells cinema tickets while enforcing the five
business rules of the booking domain, packaged for distribution and verified
with automated acceptance tests written in the Given/When/Then format.

CSCN73010 Software Quality III: Build and Release — Assignment 4.

## Business rules

1. A customer must be at least 13 years old to book tickets.
2. The requested ticket quantity must be greater than zero.
3. A customer cannot book more tickets than there are available seats.
4. A successful booking reduces the number of available seats.
5. A sold-out movie cannot accept additional bookings.

## Project layout

```
pyproject.toml                 package metadata and build configuration
src/movie_booking/             the distributable package
    booking_system.py          business rules
    customer.py                customer entity
    movie.py                   movie entity
    cli.py                     console entry point (movie-booking)
    __main__.py                python -m movie_booking
drivers/booking_driver.py      Application Driver used by the acceptance tests
tests/unit/                    unit tests for the domain
tests/acceptance/features/     Gherkin feature file (9 scenarios)
tests/acceptance/steps/        Given/When/Then step definitions
tests/acceptance/              pytest-bdd binding
report/report.tex              LaTeX source of the submitted PDF report
```

## Build the distributions

```bash
python3 -m venv .venv
.venv/bin/python -m pip install --upgrade pip build
.venv/bin/python -m build
```

Artifacts are written to `dist/`:

- `movie_booking_system-1.0.0.tar.gz` (source distribution)
- `movie_booking_system-1.0.0-py3-none-any.whl` (wheel)

## Install in a clean environment

```bash
python3 -m venv /tmp/mbs-clean
/tmp/mbs-clean/bin/python -m pip install dist/movie_booking_system-1.0.0-py3-none-any.whl
```

## Run the application

Both entry points are installed by the wheel and the source distribution:

```bash
/tmp/mbs-clean/bin/movie-booking
/tmp/mbs-clean/bin/python -m movie_booking --tickets 30   # exits 1: rule 3
```

## Run the tests

```bash
.venv/bin/python -m pip install -e ".[test]"
.venv/bin/python -m pytest -v
```

`pytest` runs the unit suite and all nine acceptance scenarios in a single
command; a non-zero exit status means at least one rule is broken.
