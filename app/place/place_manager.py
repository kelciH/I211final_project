# Author: Jacianna Dockery
# Date: 11/11/2026
# File: place_manager.py
# Description: Retrieve places from the database.
from flask import abort
from sqlalchemy import select, or_
from sqlalchemy.orm import selectinload
from sqlalchemy.exc import SQLAlchemyError
from extensions import db
from .place import Place
from .place_exceptions import PlaceException, PlaceNotFoundException, InvalidPlaceException, PlaceInUseException
from .place_dependencies import PlaceEarningReference, PlaceTransactionReference


class PlaceManager:


    @staticmethod
    def get_places(keywords = ""):
        try:
            # Load related categories along with the matching places. #PHASE 3 CHANGE!
            stmt = select(Place).options(selectinload(Place.categories))

            # split the search text into individual keywords
            search_terms = keywords.split()

            # Match each word against the place name
            conditions = []
            for word in search_terms:
                conditions.append(Place.place.like(f"%{word}%"))
                conditions.append(Place.description.like(f"%{word}%"))

            # Include places that match any of the conditions
            if conditions:
                stmt = stmt.where(or_(*conditions))

            # execute the query
            return db.session.scalars(stmt).all()

        except SQLAlchemyError as error:
            # friendly message
            raise PlaceException(
                "We couldn't load the places. Please try again later."
            ) from error

    @staticmethod
    def get_place(place_id):
        # Retrieve one place for viewing or editing.
        try:
            stmt = select(Place).where(Place.place_id == place_id)
            place = db.session.scalar(stmt)

            if place is None:
                raise PlaceNotFoundException(
                    "The requested place could not be found."
                )
            return place

        except SQLAlchemyError as error:
            db.session.rollback()
            raise PlaceException(
                "We couldn't load this place. Please try again later."
            ) from error

    @staticmethod
    def validate_place_data(place_data):
        # checking  the data before adding or updating a record.
        name = place_data.get("place", "").strip()
        description = place_data.get("description", "").strip()

        if not name:
            raise InvalidPlaceException(
                "Please enter a place name."
            )
        if len(name) > 100:
            raise InvalidPlaceException(
                "The place name must be 100 characters or fewer."
            )
        if  len(description) > 500:
            raise InvalidPlaceException(
                "The description must be 500 characters or fewer."
            )
        return {
            "place": name,
            "description": description
        }
    @staticmethod
    def create_place(place_data):
        # Create a new place using the validated information.
        try:
            clean_data = PlaceManager.validate_place_data(place_data)
            new_place = Place(**clean_data)

            # Add the new object and save it to the database.
            db.session.add(new_place)
            db.session.commit()
            return new_place.place_id

        except SQLAlchemyError as error:
            db.session.rollback()
            raise PlaceException(
                "We couldn't save the new place. Please try again later."
            ) from error

    @staticmethod
    def update_place(place_id, place_data):
        try:
            clean_data = PlaceManager.validate_place_data(place_data)
            place = PlaceManager.get_place(place_id)

            place.place = clean_data["place"]
            place.description = clean_data["description"]

            # Save the changes to the existing record.
            db.session.commit()
            return True

        except SQLAlchemyError as error:
            db.session.rollback()
            raise PlaceException(
                "We couldn't update the place. Please try again later."
            ) from error

    @staticmethod
    def delete_place(place_id):
        # Delete only places that are not used by other records.
        try:
            place = PlaceManager.get_place(place_id)

            # Check the existing ORM relationship to Categories.
            if place.categories:
                raise PlaceInUseException(
                    "This place is connected to a category. "
                    "Update or remove that connection before deleting it."
                )

            # Check whether an earning record uses this place.
            earning_stmt = select(
                PlaceEarningReference.earning_id
            ).where(
                PlaceEarningReference.place_id == place_id
            ).limit(1)

            earning_id = db.session.scalar(earning_stmt)

            if earning_id is not None:
                raise PlaceInUseException(
                    "This place is used by an earning record "
                    "and cannot be deleted."
                )

            # Transaction place IDs are stored as text in this database.
            transaction_stmt = select(
                PlaceTransactionReference.transaction_id
            ).where(
                PlaceTransactionReference.place_id == str(place_id)
            ).limit(1)

            transaction_id = db.session.scalar(transaction_stmt)

            if transaction_id is not None:
                raise PlaceInUseException(
                    "This place is used by a transaction "
                    "and cannot be deleted."
                )

            # Delete the unused place and save the change.
            db.session.delete(place)
            db.session.commit()

            return True

        except PlaceException:
            db.session.rollback()
            raise

        except SQLAlchemyError as error:
            db.session.rollback()
            raise PlaceException(
                "We couldn't delete this place. Please try again later."
            ) from error

    @staticmethod
    def handle_exceptions(error):
        # Reset the session and pass errors to the central handlers.
        db.session.rollback()

        if isinstance(error, (PlaceException, PlaceNotFoundException, InvalidPlaceException, PlaceInUseException)):
            abort(404, description=str(e))
        elif isinstance(error, SQLAlchemyError):
            # Database-specific errors are handled as internal server errors
            abort(500, description=f"A database error occurred: {str(error)}")
        else:
            # all other exceptions are treated as internal server errors
            abort(500, description=str(error))






