# Author: Kelci Kempson
# Date: 11/12/26
# File: goals_manager.py
# Description: retrieve, filter, sort, and limit goals.
import math

from sqlalchemy import select
from sqlalchemy.exc import SQLAlchemyError

from extensions import db
from .goals import Goals
from .goals_exceptions import (
    GoalException,
    InvalidSortingException,
    InvalidGoalQueryException, GoalNotFoundException
)


class GoalsManager:

    @staticmethod
    def get_goals(
        min_amount=None,
        max_amount=None,
        field="",
        direction="asc",
        limit=None
    ):
        # Build one query for filtering, sorting, and limiting.
        try:
            # Check that amounts are valid nonnegative numbers.
            for amount in (min_amount, max_amount):
                if amount is not None:
                    if not math.isfinite(amount) or amount < 0:
                        raise InvalidGoalQueryException(
                        )

            # Check that the amount range is valid.
            if min_amount is not None and max_amount is not None:
                if min_amount > max_amount:
                    raise InvalidGoalQueryException(
                    )

            if direction not in ("asc", "desc"):
                raise InvalidSortingException(
                )

            if limit is not None:
                if type(limit) is not int or limit < 1:
                    raise InvalidGoalQueryException(
                    )

            stmt = select(Goals)

            # Filter goals by the selected amount range.
            if min_amount is not None:
                stmt = stmt.where(Goals.goal_amount >= min_amount)

            if max_amount is not None:
                stmt = stmt.where(Goals.goal_amount <= max_amount)

            # Pass the filtered query to the selected sorting method.
            if field == "timeframe":
                stmt = GoalsManager.sort_goals_by_time(direction, stmt)
            elif field == "type":
                stmt = GoalsManager.sort_goals_by_type(direction, stmt)
            elif field == "amount":
                stmt = GoalsManager.sort_goals_by_amount(direction, stmt)
            elif field:
                raise InvalidSortingException(
                )

            # Keep tied results in a consistent order.
            stmt = stmt.order_by(Goals.goal_id.asc())

            # Limit results when the user provides a maximum.
            if limit is not None:
                stmt = stmt.limit(limit)

            return db.session.scalars(stmt).all()

        except (SQLAlchemyError, GoalException) as error:
            GoalsManager.handle_exceptions(error)

        # Retrieve a specific goal by its id

    @staticmethod
    def get_goal(goal_id) -> Goals:
        try:
            stmt = select(Goals).filter_by(goal_id=goal_id)
            goal = db.session.scalar(stmt)

            # Handle an exception
            if not goal:
                raise GoalNotFoundException(f"Goal with ID '{goal_id}' not found.")

            return goal

        except Exception as e:
            GoalsManager.handle_exceptions(e)

# FIXING PHASE 3: added try and except blocks to code below

    @staticmethod
    def get_goals_by_amount(min_amount=None, max_amount=None):
        # Preserve the original amount-filtering method.
        try:
            return GoalsManager.get_goals(
                min_amount=min_amount,
                max_amount=max_amount
            )

        except Exception as e:
            GoalsManager.handle_exceptions(e)

    @staticmethod
    def sort_goals_by_time(direction, stmt=None):
        # Sort timeframe labels alphabetically.
        try:
            if stmt is None:
                stmt = select(Goals)

            if direction == "asc":
                return stmt.order_by(Goals.goal_timeframe.asc())
            elif direction == "desc":
                return stmt.order_by(Goals.goal_timeframe.desc())

        except Exception as e:
            GoalsManager.handle_exceptions(e)

    @staticmethod
    def sort_goals_by_type(direction, stmt=None):
        # Sort goal types alphabetically.
        try:
            if stmt is None:
                stmt = select(Goals)

            if direction == "asc":
                return stmt.order_by(Goals.goal_type.asc())
            elif direction == "desc":
                return stmt.order_by(Goals.goal_type.desc())

        except Exception as e:
            GoalsManager.handle_exceptions(e)

    @staticmethod
    def sort_goals_by_amount(direction, stmt=None):
        # Sort goal amounts numerically.
        try:
            if stmt is None:
                stmt = select(Goals)

            if direction == "asc":
                return stmt.order_by(Goals.goal_amount.asc())
            elif direction == "desc":
                return stmt.order_by(Goals.goal_amount.desc())

        except Exception as e:
            GoalsManager.handle_exceptions(e)

        # Create a new goal
    @staticmethod
    def create_goal(goal_data) -> int:
        try:
            new_goal = Goals(**goal_data)
            print("GOAL OBJECT CREATED:", new_goal)
            db.session.add(new_goal)
            db.session.commit()
            print("GOAL COMMITED")
            return new_goal.goal_id

        except Exception as e:
            print("CREATE GOAL ERROR:", repr(e))
            GoalsManager.handle_exceptions(e)

        # Update an existing goal
    @staticmethod
    def update_goal(updated_data) -> bool:
        try:
            # Retrieve the goal object to update
            goal_id = updated_data['goal_id']
            goal = GoalsManager.get_goal(goal_id)

            if not goal:
                raise GoalNotFoundException(f"Goal with ID '{goal_id}' not found.")

            # Update the goal's attributes
            for key, value in updated_data.items():
                if hasattr(goal, key):
                    setattr(goal, key, value)

                # Commit the changes
            db.session.commit()
            return True
        except Exception as e:
            GoalsManager.handle_exceptions(e)

        # Delete an existing goal
    @staticmethod
    def delete_goal(goal_id) -> bool:
        try:
            # Retrieve the goal to delete
            goal = GoalsManager.get_goal(goal_id)
            if not goal:
                raise GoalNotFoundException(f"goal with ID '{goal_id}' not found.")

            # Commit the changes
            db.session.delete(goal)
            db.session.commit()
            return True
        except Exception as e:
            GoalsManager.handle_exceptions(e)

    @staticmethod
    def handle_exceptions(error):
        # Reset the session and pass errors to the central handlers.
        db.session.rollback()


        if isinstance(error, GoalException):
            raise error

        raise GoalException(
        ) from error
