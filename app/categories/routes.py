# Author: Jacianna Dockery
# Date: 11/18/2026
# File: routes.py
# Description: routes for the Categories page

from flask_login import login_required

from app.auth.auth_tools import role_required
from . import bp
from .category_controller import CategoryController
from .category_form import CategoryForm


@bp.route("/")
def categories():
   # send requests for the Categories page to its controller.
    return CategoryController.index()

@bp.route('/create', methods = ['GET', 'POST'])
@login_required
@role_required("admin")
def create():
    return CategoryController.create()

@bp.route('/<int:category_id>/edit', methods = ['GET', 'POST'])
@login_required
@role_required("admin")
def edit(category_id):
    return CategoryController.edit(category_id)

@bp.route('/<int:category_id>/delete', methods=['GET'])
@login_required
@role_required("admin")
def delete(category_id):
    return CategoryController.delete_category(category_id)

