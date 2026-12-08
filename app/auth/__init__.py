# Author: Kelci Kempson
# Date: 12/8/26
# File: __init__.py
# Description: auth init

from flask import Blueprint
from . import auth_tools

bp = Blueprint("auth", __name__, url_prefix="/auth", static_folder="static", template_folder="templates")

from . import routes

