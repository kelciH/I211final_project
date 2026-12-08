# Author: Kelci Kempson
# Date: 12/8/26
# File: auth_manager.py
# Description: def AuthManager

from flask import abort, flash
from sqlalchemy import select, or_
from .auth_exceptions import UserAlreadyExistsException, InvalidCredentialsException
from extensions import db, bcrypt
from app.user.user import User


class AuthManager:
    # user registration
    @staticmethod
    def register_user(fullname, email, username, password, role):
        try:
            # Retrieve the user by username
            stmt = select(User).where(or_(User.username == username, User.email == email))
            user = db.session.scalar(stmt)

            # raise UserAlreadyExistsException if the user already exists
            if user:
                raise UserAlreadyExistsException(f"Registration failed. '{username}' or '{email}' already exists.")

            hashed_password = (
                bcrypt.generate_password_hash(password).decode('utf-8'))

            # Create a User object
            user = User(fullname=fullname, email=email, username=username,
                        password=hashed_password, role=role)

            # Add the user to the database
            db.session.add(user)
            db.session.commit()
            return user
        except Exception as e:
            AuthManager.handle_exceptions(e)

    # user authentication
    @staticmethod
    def authenticate_user(username, password):
        try:
            # Check if the user already exists
            stmt = select(User).where(User.username == username)
            user = db.session.scalar(stmt)

            # Check if the password is correct
            if user and bcrypt.check_password_hash(user.password, password):
                return user
            else:
                # username or password is incorrect
                raise InvalidCredentialsException("Username or password is incorrect.")
        except Exception as e:
            AuthManager.handle_exceptions(e)

    # Dedicated method for handling authentication related exceptions
    @staticmethod
    def handle_exceptions(e) -> None:
        db.session.rollback()
        if isinstance(e, (UserAlreadyExistsException, InvalidCredentialsException)):
            flash(str(e), 'error')
        elif isinstance(e, Exception):
            abort(500, description=f"An unexpected error occurred: {str(e)}")
        else:
            abort(500, description="An unknown error occurred.")

