# Author: Kelci Kempson
# Date: 12/8/26
# File: auth_exceptions.py
# Description: the exceptions for auth

class UserAlreadyExistsException(Exception):
    """Exception raised when the email or username already exists."""
    pass

class InvalidCredentialsException(Exception):
    """Exception raised when the provided credentials are invalid."""
    pass
