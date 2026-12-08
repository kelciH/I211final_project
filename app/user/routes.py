# Author: Louie Zhu
# Date: 2/12/2025
# File: routes.py
# Description: Define routes related to the user object
from .user_controller import UserController
from . import bp

# user welcome page
@bp.route('/')
@bp.route('/index')
def index():
    return UserController.index()

# display user profile
@bp.route('/<int:user_id>')
@bp.route('/<int:user_id>/profile')
def profile(user_id):
    return UserController.profile(user_id)
