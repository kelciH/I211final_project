# Author: Louie Zhu
# Date: 2/12/2025
# File: routes.py
# Description: Define routes related to the user object
from flask import abort
from flask_login import current_user, login_required

from . import bp
from .user_controller import UserController


# Display the user welcome page.
@bp.route("/")
@bp.route("/index")
def index():
    return UserController.index()


# Allow profile access only to the account owner or an admin.
@bp.route("/<int:user_id>")
@bp.route("/<int:user_id>/profile")
@login_required
def profile(user_id):
    user_role = (current_user.role or "").strip().lower()

    # Block regular users from viewing another person's profile.
    if current_user.user_id != user_id and user_role != "admin":
        abort(403)

    return UserController.profile(user_id)
