# Author: Jacianna Dockery
# Date: 11/11/2026
# File: place_exceptions.py
# Description: define the exceptions for the places file

class PlaceException(Exception):
    # Base exception for place-related errors.
    pass


class PlaceNotFoundException(PlaceException):
    # Raised when the requested place does not exist.
    pass


class InvalidPlaceException(PlaceException):
    # Raised when submitted place information is invalid.
    pass


class PlaceInUseException(PlaceException):
    # Raised when other records prevent a place from being deleted.
    pass



