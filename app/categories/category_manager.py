# Author: Jacianna Dockery
# Date: 11/11/2026
# File: category_manager.py
# Description: Retrieve categories from the database.
from typing import NoReturn
from flask import abort
from sqlalchemy import select
from sqlalchemy.orm import selectinload
from sqlalchemy.exc import SQLAlchemyError
from extensions import db
from .category import Category
from .category_exceptions import CategoryException


class CategoryManager:

    @staticmethod
    def get_categories():
        try:
            # Load the related places along with the categories
            stmt = select(Category).options(selectinload(Category.place))

            return db.session.scalars(stmt).all()

        except SQLAlchemyError as error:
            raise CategoryException(
                "We couldn't load the categories. Please try again later."
            ) from error

    @staticmethod
    def get_category(category_id) -> Category:
        try:
            stmt = select(Category).filter_by(category_id=category_id)
            category = db.session.scalar(stmt)

            # Handle an exception
            if not category:
                raise CategoryException(f"Category with ID '{category_id}' not found.")

            return category

        except Exception as e:
            CategoryManager.handle_exceptions(e)

    @staticmethod
    def create(category_data) -> int:
        try:
            new_category = Category(**category_data)
            db.session.add(new_category)
            db.session.commit()
            return new_category.category_id
        except Exception as e:
            CategoryManager.handle_exceptions(e)

    @staticmethod
    def edit_category(updated_data) -> bool:
        try:
            # Retrieve the goal object to update
            category_id = updated_data['category_id']
            category = CategoryManager.get_category(category_id)

            if not category:
                raise CategoryException(f"Category with ID '{category_id}' not found.")

            # Update the movie's attributes
            for key, value in updated_data.items():
                if hasattr(category, key):
                    setattr(category, key, value)

                # Commit the changes
            db.session.commit()
            return True
        except Exception as e:
            CategoryManager.handle_exceptions(e)

    @staticmethod
    def delete_category(category_id) -> bool:
        try:
            # Retrieve the category to delete
            category = CategoryManager.get_category(category_id)
            if not category:
                raise CategoryException(f"Category with ID '{category_id}' not found.")

            # Commit the changes
            db.session.delete(category)
            db.session.commit()
            return True
        except Exception as e:
            CategoryManager.handle_exceptions(e)

    @staticmethod
    def handle_exceptions(e) -> NoReturn:
        db.session.rollback()
        # Call abort from flask here. This will raise an HTTPException
        # and trigger the centralized error handlers in app/__init__.py
        if isinstance(e, (CategoryException)):
            abort(404, description=str(e))
        elif isinstance(e, SQLAlchemyError):
            # Database-specific errors are handled as internal server errors
            abort(500, description=f"A database error occurred: {str(e)}")
        else:
            # all other exceptions are treated as internal server errors
            abort(500, description=str(e))



