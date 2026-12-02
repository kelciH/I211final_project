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
    InvalidGoalQueryException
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

    @staticmethod
    def get_goals_by_amount(min_amount=None, max_amount=None):
        # Preserve the original amount-filtering method.
        return GoalsManager.get_goals(
            min_amount=min_amount,
            max_amount=max_amount
        )

    @staticmethod
    def sort_goals_by_time(direction, stmt=None):
        # Sort timeframe labels alphabetically.
        if stmt is None:
            stmt = select(Goals)

        if direction == "asc":
            return stmt.order_by(Goals.goal_timeframe.asc())
        elif direction == "desc":
            return stmt.order_by(Goals.goal_timeframe.desc())

        raise InvalidSortingException(
        )

    @staticmethod
    def sort_goals_by_type(direction, stmt=None):
        # Sort goal types alphabetically.
        if stmt is None:
            stmt = select(Goals)

        if direction == "asc":
            return stmt.order_by(Goals.goal_type.asc())
        elif direction == "desc":
            return stmt.order_by(Goals.goal_type.desc())

        raise InvalidSortingException(
        )

    @staticmethod
    def sort_goals_by_amount(direction, stmt=None):
        # Sort goal amounts numerically.
        if stmt is None:
            stmt = select(Goals)

        if direction == "asc":
            return stmt.order_by(Goals.goal_amount.asc())
        elif direction == "desc":
            return stmt.order_by(Goals.goal_amount.desc())

        raise InvalidSortingException(
        )

    @staticmethod
    def handle_exceptions(error):
        # Reset the session and pass errors to the central handlers.
        db.session.rollback()

        if isinstance(error, GoalException):
            raise error

        raise GoalException(
        ) from error
