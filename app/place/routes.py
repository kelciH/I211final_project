# Author: Jacianna Dockery
# Date: 11/11/2026
# File: routes.py
# Description: Define the places route

from flask_login import login_required

from . import bp
from .place_controller import PlaceController
from app.auth.auth_tools import role_required


@bp.route("/")
@login_required
def index():
    # Display places and search results.
    return PlaceController.index()


@bp.route("/create", methods=["GET", "POST"])
@login_required
@role_required("admin")
def create():
    # Display the form or process a new place.
    return PlaceController.create()


@bp.route("/<int:place_id>/edit", methods=["GET", "POST"])
@login_required
@role_required("admin")
def edit(place_id):
    # Display the form or process an existing place.
    return PlaceController.edit(place_id)

@bp.route("/<int:place_id>/delete", methods=["GET", "POST"])
@login_required
@role_required("admin")
def delete(place_id):
    # Display the confirmation page or process confirmed deletion.
    return PlaceController.delete(place_id)
