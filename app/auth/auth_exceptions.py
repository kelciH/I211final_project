# Author: Kelci Kempson
# Date: 12/8/26
# File: auth_exceptions.py
# Description: the exceptions for auth

# Define errors that can occur during authentication.

class UserAlreadyExistsException(Exception):
    # The username or email is already registered.
    pass


class InvalidCredentialsException(Exception):
    # The username or password is incorrect.
    pass


class InvalidRegistrationException(Exception):
    # Registration information cannot be processed.
    pass


class AuthenticationDatabaseException(Exception):
    # A database operation failed during authentication.
    pass
