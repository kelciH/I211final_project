# Author: Kelci Kempson
# Date: 12/8/26
# File: auth_manager.py
# Description: def AuthManager

from sqlalchemy import select, or_
from sqlalchemy.exc import SQLAlchemyError, IntegrityError

from extensions import db, bcrypt
from app.user.user import User
from .auth_exceptions import (
    UserAlreadyExistsException,
    InvalidCredentialsException,
    InvalidRegistrationException,
    AuthenticationDatabaseException,
)


class AuthManager:

    @staticmethod
    def register_user(fullname, email, username, password, role):
        try:
            # Check whether the username or email is already used.
            stmt = select(User).where(
                or_(User.username == username, User.email == email)
            )

            existing_user = db.session.scalar(stmt)

            if existing_user:
                raise UserAlreadyExistsException(
                    "That username or email is already registered."
                )

            # Bcrypt accepts passwords up to 72 bytes.
            if len(password.encode("utf-8")) > 72:
                raise InvalidRegistrationException(
                    "Your password is too long. Please use a shorter password."
                )

            # Store a password hash instead of the original password.
            hashed_password = bcrypt.generate_password_hash(
                password
            ).decode("utf-8")

            user = User(
                fullname=fullname,
                email=email,
                username=username,
                password=hashed_password,
                role=role,
            )

            db.session.add(user)
            db.session.commit()

            return user

        except IntegrityError as error:
            # Handle a duplicate detected when saving the account.
            db.session.rollback()
            raise UserAlreadyExistsException(
                "The account could not be created. "
                "That username or email may already be registered."
            ) from error

        except SQLAlchemyError as error:
            db.session.rollback()
            raise AuthenticationDatabaseException(
                "We couldn't create your account. Please try again later."
            ) from error

    @staticmethod
    def authenticate_user(username, password):
        try:
            # Find the account associated with the supplied username.
            stmt = select(User).where(User.username == username)
            user = db.session.scalar(stmt)

            password_matches = False

            if user:
                try:
                    password_matches = bcrypt.check_password_hash(
                        user.password, password
                    )
                except (ValueError, TypeError):
                    # Treat an unusable password hash as invalid credentials.
                    password_matches = False

            if not password_matches:
                raise InvalidCredentialsException(
                    "Username or password is incorrect."
                )

            return user

        except SQLAlchemyError as error:
            db.session.rollback()
            raise AuthenticationDatabaseException(
                "We couldn't log you in. Please try again later."
            ) from error

