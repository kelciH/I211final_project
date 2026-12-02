# Author: Kelci Kempson
# Date: 11/12/26
# File: goals_controller.py
# Description: controller goals

from flask import render_template, request
from jinja2 import TemplateError
from .goals_manager import GoalsManager
from .goals_exceptions import GoalException, InvalidGoalQueryException


class GoalsController:
    @staticmethod
    def index():
        try:
            # Convert nonempty values explicitly so invalid text is not ignored.
            min_text = request.args.get("min_amount", "").strip()
            max_text = request.args.get("max_amount", "").strip()
            limit_text = request.args.get("limit", "").strip()
            try:
                min_amount = float(min_text) if min_text else None
                max_amount = float(max_text) if max_text else None
                limit = int(limit_text) if limit_text else None
            except ValueError as error:
                raise InvalidGoalQueryException(
                ) from error

            goals = GoalsManager.get_goals(
                min_amount=min_amount,
                max_amount=max_amount,
                field=request.args.get("field", ""),
                direction=request.args.get("direction", "asc"),
                limit=limit
            )
            return render_template("goals.html", goals=goals)
        except TemplateError as error:
            raise GoalException("We couldn't display the goals page. Please try again later.") from error
