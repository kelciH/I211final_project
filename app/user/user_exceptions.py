# Author: Kelci Kempson
# Date: 12/8/26
# File: user_exceptions.py
# Description: the exceptions for the user

class UserNotFoundException(Exception):
    """Exception raised when a user is not found in the database."""
    pass

