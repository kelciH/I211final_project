# Author: Kelci Kempson
# Date: 11/12/26
# File: goals_controller.py
# Description: controller goals

from flask import render_template, request, flash, redirect, url_for
from jinja2 import TemplateError

from .goals_form import GoalForm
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
            delete = request.args.get('delete', '').lower() == 'true'
            selected_goal_id = request.args.get('goal_id', type=int)

            return render_template(
                "goals.html",
                goals=goals,
                delete=delete,
                selected_goal_id=selected_goal_id
            )
        except TemplateError as error:
            print("TEMPLATE ERROR:", repr(error))
            raise GoalException("We couldn't display the goals page. Please try again later.") from error

# Create a new movie
    @staticmethod
    def create():
        # Instantiate the form
        form = GoalForm()
        print("CREATE METHOD STARTED")
        # # Populate genre choices dynamically
        # genres = GoalsManager.get_goals_by_amount()
        # form.amount.choices = [(g.genre_id, g.genre) for g in genres]

        # Handle form submission: POST request + validation
        if form.validate_on_submit():
            # Get the validated form data
            goal_data = form.data
            print("FORM VALIDATION PASSED")
            print("GOAL DATA:", goal_data)
            goal_data = {
                'goal_type': form.goal_type.data,
                'goal_timeframe': form.goal_timeframe.data,
                'goal_amount': float(form.goal_amount.data)
            }

            # Create the goal
            goal = GoalsManager.create_goal(goal_data)
            print("GOAL CREATE:", goal)

            # Redirect to the detail page
            flash(f"Goal added successfully.", "success")
            return redirect(url_for('goals.goals'))
        # If validation failed, display errors
        elif request.method == 'POST':
            print("FORM VALIDATION ERRORS:", form.errors)
            for field, errors in form.errors.items():
                for error in errors:
                    # This flashes each specific error (e.g., "Title: This field is required")
                    flash(f"{getattr(form, field).label.text}: {error}", "danger")

        # Handle GET request to display the form
        return render_template('upsert.html', form=form,
                               title="Create New Goal", goal_id=None)

        # Edit an existing movie

    @staticmethod
    def edit(goal_id):
        # 1. Retrieve the movie from the database
        goal = GoalsManager.get_goal(goal_id)

        # 2. Instantiate the form and pre-populate it with the movie object
        form = GoalForm(obj=goal)

        # # 3. Populate genre choices
        # genres = MovieManager.get_movie_genres()
        # form.genre_id.choices = [(g.genre_id, g.genre) for g in genres]

        # 4. Handle POST (Form Submission)
        if form.validate_on_submit():
            # Get validated data (this converts strings to Date/Int objects)
            updated_data = {k: v for k, v in form.data.items()
                            if k not in ['submit', 'csrf_token']}

            # Add the movie_id to the data
            updated_data['goal_id'] = goal_id

            # Update the movie in the database
            GoalsManager.update_goal(updated_data)

            flash("The goal has been successfully updated.", "info")
            return redirect(url_for('goals.goals', goal_id=goal_id))

        # 5. Handle GET request to display the edit form
        return render_template('upsert.html', form=form,
                               title="Edit Goal Details", goal_id=goal_id)

    # Delete an existing goal
    @staticmethod
    def delete(goal_id):
        GoalsManager.delete_goal(goal_id)
        flash("The goal has been successfully deleted.", "info")
        return redirect(url_for('goals.goals'))
