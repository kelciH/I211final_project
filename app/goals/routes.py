# Author: Jacianna Dockery
# Date: 11/19/2026
# File: routes.py
# Description: Send Goals page requests to its controller.

from flask_login import login_required


from app.auth.auth_tools import role_required
from . import bp
from .goals_controller import GoalsController


@bp.route("/")
def goals():
    # Send requests to the Goals controller. 
    return GoalsController.index()

# Create new goal
@bp.route('/create', methods=['GET', 'POST'])
@login_required
@role_required("admin")
def create():
    return GoalsController.create()

# Edit an existing goal
@bp.route('/<int:goal_id>/edit', methods=['GET', 'POST'])
@login_required
@role_required("admin")
def edit(goal_id):
    return GoalsController.edit(goal_id)

# Delete an existing goal
@bp.route('/<int:goal_id>/delete', methods=['POST'])
@login_required
@role_required("admin")
def delete(goal_id):
    return GoalsController.delete(goal_id)





