"""
Module: Entry Point (main.py)
Purpose: Bootstraps the University Course System application.

Description:
    This script serves as the primary execution point for the application.
    It adheres to the separation of concerns principle by performing no
    business logic itself; instead, it immediately delegates control to
    the `controller` module to initialize the application loop, load data,
    and render the User Interface.

Usage:
    Run this file directly to start the program
"""

import controller


def main():
    """
    Main execution function.
    """
    # Start the application controller
    controller.run()


if __name__ == "__main__":
    main()
