# Author: Jacianna Dockery
# Date: 11/19/2026
# File: routes.py
# Description: Send Goals page requests to its controller.

from . import bp
from .goals_controller import GoalsController


@bp.route("/")
def goals():
    # Send requests to the Goals controller. 
    return GoalsController.index()


