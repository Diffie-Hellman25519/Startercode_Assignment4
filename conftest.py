"""Root pytest configuration: loads the acceptance step definitions for the
whole session and keeps unit and acceptance suites in one command."""

pytest_plugins = ["tests.acceptance.steps.booking_steps"]
