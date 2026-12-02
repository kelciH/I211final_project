# Author: Jacianna Dockery
# Date: 11/11/2026
# File: place_controller.py
# Description: Load places and display the Places page.

from flask import render_template, request, redirect, url_for
from jinja2 import TemplateError

from .place_manager import PlaceManager
from .place_form import PlaceForm, DeletePlaceForm
from .place_exceptions import PlaceException


class PlaceController:

    @staticmethod
    def index():
        try:
            # Read the search text and retrieve matching places.
            keywords = request.args.get("search", "").strip()
            places = PlaceManager.get_places(keywords)

            return render_template(
                "places/index.html",
                places=places,
                search=keywords
            )

        except TemplateError as error:
            raise PlaceException(
                "We couldn't display the Places page."
            ) from error

    @staticmethod
    def create():
        try:
            form = PlaceForm()

            # Save the record after a valid form submission.
            if form.validate_on_submit():
                place_data = {
                    "place": form.place.data,
                    "description": form.description.data
                }

                PlaceManager.create_place(place_data)

                return redirect(url_for("place.index"))

            return render_template(
                "places/upsert.html",
                form=form,
                title="Add Place"
            )

        except TemplateError as error:
            raise PlaceException(
                "We couldn't display the Add Place form."
            ) from error

    @staticmethod
    def edit(place_id):
        try:
            # Populate the form with the existing place.
            place = PlaceManager.get_place(place_id)
            form = PlaceForm(obj=place)

            if form.validate_on_submit():
                place_data = {
                    "place": form.place.data,
                    "description": form.description.data
                }

                PlaceManager.update_place(place_id, place_data)

                return redirect(url_for("place.index"))

            return render_template(
                "places/upsert.html",
                form=form,
                title="Edit Place"
            )

        except TemplateError as error:
            raise PlaceException(
                "We couldn't display the Edit Place form."
            ) from error


    @staticmethod
    def delete(place_id):
        try:
            # Retrieve the place before displaying its confirmation page.
            place = PlaceManager.get_place(place_id)
            form = DeletePlaceForm()

            # Delete only after a valid POST submission.
            if form.validate_on_submit():
                PlaceManager.delete_place(place_id)

                return redirect(url_for("place.index"))

            # Return a validation response if form protection fails.
            status = 400 if request.method == "POST" else 200

            return render_template(
                "places/delete.html",
                place=place,
                form=form
            ), status

        except TemplateError as error:
            raise PlaceException(
                "We couldn't display the delete confirmation page."
            ) from error
