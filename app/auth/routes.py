# Author: Kelci Kempson
# Date: 12/8/26
# File: routes.py
# Description: the auth routes
from flask_login import login_required

from . import bp
from .auth_controller import AuthController

# user registration
@bp.route('/register', methods=['GET', 'POST'])
def register():
    return AuthController.register()

# user login
@bp.route('/login', methods=['GET', 'POST'])
def login():
    return AuthController.login()

# user logout
@bp.route('/logout', methods=['GET', 'POST'])
@login_required
def logout():
    return AuthController.logout()
