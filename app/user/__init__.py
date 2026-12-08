# Author: Louie Zhu
# Date: 2/12/2025
# File: __init__.py
# Description: Create blueprint
from flask import Blueprint

bp = Blueprint('user', __name__, url_prefix="/users", static_folder="static", template_folder='templates')

from . import routes