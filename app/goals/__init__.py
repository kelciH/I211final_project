# Author: Kelci Kempson
# Date: 11/11/26
# File: __init__.py
# Description: initializing bp
from flask import Blueprint

# Create the Goals blueprint.
bp = Blueprint(
    "goals",
    __name__,
    url_prefix="/goals",
    static_folder="static",
    template_folder="templates"
)

# Load the routes after creating the blueprint.
from . import routes
