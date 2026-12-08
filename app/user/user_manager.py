# Author: Louie Zhu
# Date: 2/12/2025
# File: user_manager.py
# Description: Define the UserManager class
from typing import NoReturn

from flask import abort
from sqlalchemy import select
from sqlalchemy.exc import SQLAlchemyError
from extensions import db
from .user import User
from .user_exceptions import UserNotFoundException


class UserManager:
    @staticmethod
    def get_user(user_id):
        try:
            stmt = select(User).filter_by(user_id=user_id)
            user = db.session.scalar(stmt)
            if user:
                return True, user
            else:
                return False, f"User with ID {user_id} was not found."
        except SQLAlchemyError as e:
            db.session.rollback()
            return False, f"An database error occurred: {str(e.__dict__['orig'])}."
        except Exception as e:
            db.session.rollback()
            return False, f"An unexpected error occurred: {str(e.__dict__['orig'])}"

# Dedicated method for handling user-related exceptions
    @staticmethod
    def handle_exceptions(e) -> NoReturn:
        db.session.rollback()
        # Call abort from flask here. This will raise an HTTPException
        # and trigger the centralized error handlers in app/__init__.py
        if isinstance(e, (UserNotFoundException)):
            abort(404, description=str(e))
        elif isinstance(e, SQLAlchemyError):
            # Database-specific errors are handled as internal server errors
            abort(500, description=f"A database error occurred: {str(e)}")
        else:
            # all other exceptions are treated as internal server errors
            abort(500, description=str(e))
