# Author: Kelci Kempson
# Date: 12/8/26
# File: auth_controller.py
# Description: def AuthController

from flask import render_template, request, flash, redirect, url_for
from flask_login import login_user, logout_user
from .auth_manager import AuthManager
from .auth_forms import RegistrationForm, LoginForm


class AuthController:
    # user registration
    @staticmethod
    def register():
        form = RegistrationForm()

        # If the form is submitted and validation passes, register the user
        if form.validate_on_submit():
            fullname = form.fullname.data
            email = form.email.data
            username = form.username.data
            password = form.password.data
            role = 'User'  # Default role

            user = AuthManager.register_user(fullname, email, username, password, role)
            if user:
                login_user(user)
                flash(f"User {username} registered successfully!", "success")
                return redirect(url_for('user.profile', user_id=user.user_id))

        # validation failed; display errors
        elif request.method == 'POST':
            for field, errors in form.errors.items():
                for error in errors:
                    flash(f"Error in {getattr(form, field).label.text}: {error}", "error")

        # Render the registration form
        return render_template('auth/register.html', form=form)

    # user login
    @staticmethod
    def login():
        form = LoginForm()
        # if the form is submitted and validation passes, log the user in
        if form.validate_on_submit():
            username = form.username.data
            password = form.password.data
            remember = form.remember.data

            user = AuthManager.authenticate_user(username, password)
            if user:
                login_user(user, remember=remember)
                flash(f"Welcome back, {user.fullname}!", "success")
                return redirect(url_for('user.profile', user_id=user.user_id))

        # if validation fails, display errors
        elif request.method == 'POST':
            for field, errors in form.errors.items():
                for error in errors:
                    flash(f"Error in {getattr(form, field).label.text}: {error}", "error")

        # Render the login form
        return render_template('auth/login.html', form=form)

    # user logout
    @staticmethod
    def logout():
        # If the request is a POST, log the user out
        if request.method == 'POST':
            logout_user()
            flash("Thank you for your visit. You have been logged out.", "info")
            return redirect(url_for('user.index'))

        # If the request is not a POST, render the logout page
        return render_template('auth/logout.html')
