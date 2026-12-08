# Author: Kelci Kempson
# Date: 12/8/26
# File: auth_tools.py
# Description: the tools used in auth

from functools import wraps
from flask import flash, redirect, url_for, request
from flask_login import current_user
from extensions import db, login_manager
from sqlalchemy import select
from app.user.user import User

# user loader callback used to load the user object from the session.
@login_manager.user_loader
def load_user(user_id):
    return db.session.scalar(select(User).filter_by(user_id=user_id))

# Handle unauthenticated access to protected routes@login_manager.unauthorized_handler
def unauthorized_callback():
    flash ("You must log in to view this page.", "warning")
    return redirect(url_for('auth.login'))

# define custom decorator for RBAC
def role_required(*roles):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            if not current_user.is_authenticated or current_user.role.lower() not in [role.lower() for role in roles]:
                flash("You don't have permission to access this page.", "danger")
                return redirect(url_for("auth.login"))
            return func(*args, **kwargs)
        return wrapper
    return decorator
