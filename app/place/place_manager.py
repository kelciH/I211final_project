# Author: Jacianna Dockery
# Date: 11/11/2026
# File: place_manager.py
# Description: Retrieve places from the database.

from sqlalchemy import select, or_
from sqlalchemy.exc import SQLAlchemyError
from extensions import db
from .place import Place
from .place_exceptions import PlaceException, PlaceNotFoundException, InvalidPlaceException


class PlaceManager:


    @staticmethod
    def get_places(keywords = ""):
        try:
            # Create a query that selects all places
            stmt = select(Place)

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



