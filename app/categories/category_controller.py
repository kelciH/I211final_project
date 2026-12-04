# Author: Jacianna Dockery
# Date: 11/18/2026
# File: category_controller.py
# Description: controller for the Categories page

from flask import render_template, abort, flash, url_for, redirect, request
from jinja2 import TemplateError
from .category_form import CategoryForm
from .category_manager import CategoryManager

class CategoryController:

    @staticmethod
    def index():
     # load the Categories with their related places
        try:
            categories = CategoryManager.get_categories()

            return render_template('categories/category.html', categories=categories)


        except TemplateError as e:
            # Send rendering errors to the centralized handler.
            abort(500)

    @staticmethod
    def create():

        form = CategoryForm()

        if form.validate_on_submit():

            category_data = form.data
            category_data.pop('submit', None)
            category_data.pop('csrf_token', None)

            category_id = CategoryManager.create(category_data)

            flash(f'Category {category_id} created successfully!', 'success')
            return redirect(url_for('categories.categories'))
        elif request.method == 'POST':
            for field, errors in form.errors.items():
                for error in errors:
                    flash(f"{getattr(form, field).label.text}: {error}", "danger")
        return render_template('categories/upsert.html', form = form, title="Create New Category", category_id = None)

    @staticmethod
    def edit(category_id):
        #Retrieve the category from the database
        category = CategoryManager.get_category(category_id)

        #Instantiate the form and pre-populate
        form = CategoryForm(obj=category)

        # 4. Handle POST (Form Submission)
        if form.validate_on_submit():
            # Get validated data (this converts strings to Date/Int objects)
            updated_data = {k: v for k, v in form.data.items()
                            if k not in ['submit', 'csrf_token']}

            # Add the category_id to the data
            updated_data['category_id'] = category_id

            # Update the category in the database
            CategoryManager.edit_category(updated_data)

            flash("The category has been successfully updated.", "info")
            return redirect(url_for('categories.categories', category_id=category_id))

        # 5. Handle GET request to display the edit form
        return render_template('categories/upsert.html', form=form,
                               title="Edit Category Details", category_id=category_id)

    @staticmethod
    def delete_category(category_id):
        CategoryManager.delete_category(category_id)
        flash("The category has been successfully deleted.", "info")
        return redirect(url_for('categories.categories'))