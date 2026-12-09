# Author: Kelci Kempson
# Date: 12/8/26
# File: auth_tools.py
# Description: the tools used in auth

from functools import wraps
from flask import flash, redirect, url_for, request, abort
from flask_login import current_user
from extensions import db, login_manager
from sqlalchemy import select
from app.user.user import User

# Load the user object from the session.
@login_manager.user_loader
def load_user(user_id):
    return db.session.scalar(
        select(User).filter_by(user_id=user_id)
    )


# Redirect visitors to login when authentication is required.
@login_manager.unauthorized_handler
def unauthorized_callback():
    flash("You must log in to view this page.", "warning")
    return redirect(url_for("auth.login"))


# Restrict access based on the user's role.
def role_required(*roles):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            # Require login before checking the user's role.
            if not current_user.is_authenticated:
                return login_manager.unauthorized()

            # Compare roles without capitalization differences.
            user_role = (current_user.role or "").strip().lower()
            allowed_roles = [
                role.strip().lower() for role in roles
            ]

            # Deny access if the user's role is not allowed.
            if user_role not in allowed_roles:
                abort(403)

            return func(*args, **kwargs)

        return wrapper

    return decorator
