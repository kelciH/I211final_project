# Author: Kelci Kempson
# Date: 11/11/26
# File: __init__.py
# Description: initializing the flask application
from flask import Flask, render_template, flash
from extensions import db, login_manager, bcrypt
from database import init_db


def create_app():
    app = Flask(__name__)

    # Development key for form protection and flash messages.
    app.secret_key = "personal-finance-tracker-development-key"

    # Configure and initialize the database and extensions.
    init_db(app)
    db.init_app(app)
    login_manager.init_app(app)
    bcrypt.init_app(app)

    # Register the application blueprints.
    from .goals import bp as goals_bp
    app.register_blueprint(goals_bp)

    from .place import bp as place_bp
    app.register_blueprint(place_bp)

    from .categories import bp as categories_bp
    app.register_blueprint(categories_bp)

    from .user import bp as user_bp
    app.register_blueprint(user_bp)

    from .auth import bp as auth_bp
    app.register_blueprint(auth_bp)

    # Import domain exceptions and authentication forms.
    from .goals.goals_exceptions import GoalException
    from .categories.category_exceptions import CategoryException

    from .place.place_exceptions import (
        PlaceException,
        PlaceNotFoundException,
        InvalidPlaceException,
        PlaceInUseException,
    )

    from .auth.auth_forms import RegistrationForm, LoginForm

    from .auth.auth_exceptions import (
        UserAlreadyExistsException,
        InvalidCredentialsException,
        InvalidRegistrationException,
        AuthenticationDatabaseException,
    )

    @app.errorhandler(UserAlreadyExistsException)
    def handle_duplicate_account(error):
        # Redisplay registration when account details are already used.
        flash(str(error), "error")
        return render_template(
            "auth/register.html",
            form=RegistrationForm(),
        ), 409

    @app.errorhandler(InvalidRegistrationException)
    def handle_invalid_registration(error):
        # Explain why registration could not be processed.
        flash(str(error), "error")
        return render_template(
            "auth/register.html",
            form=RegistrationForm(),
        ), 400

    @app.errorhandler(InvalidCredentialsException)
    def handle_invalid_credentials(error):
        # Redisplay login with a general credentials error.
        flash(str(error), "error")
        return render_template(
            "auth/login.html",
            form=LoginForm(),
        ), 401

    @app.errorhandler(AuthenticationDatabaseException)
    def handle_authentication_database_error(error):
        # Log authentication failures without showing database details.
        app.logger.error("Authentication failed: %s", error)
        return (
            "We couldn't process your request. Please try again later.",
            500,
        )

    @app.errorhandler(403)
    def handle_access_denied(error):
        # Explain when the user does not have permission.
        return render_template("errors/403.html"), 403

    @app.errorhandler(PlaceNotFoundException)
    def handle_place_not_found(error):
        # Explain when the requested place does not exist.
        return render_template(
            "errors/place_error.html",
            message=str(error),
        ), 404

    @app.errorhandler(InvalidPlaceException)
    def handle_invalid_place(error):
        # Explain why submitted place information is invalid.
        return render_template(
            "errors/place_error.html",
            message=str(error),
        ), 400

    @app.errorhandler(PlaceInUseException)
    def handle_place_in_use(error):
        # Explain when related records prevent deletion.
        return render_template(
            "errors/place_error.html",
            message=str(error),
        ), 409

    @app.errorhandler(PlaceException)
    @app.errorhandler(GoalException)
    @app.errorhandler(CategoryException)
    @app.errorhandler(500)
    def handle_application_error(error):
        # Provide a consistent response for other application failures.
        app.logger.error("Page loading failed: %s", error)
        return "We couldn't load this page. Please try again later.", 500

    # Register the homepage route from its separate file.
    from .routes import register_routes
    register_routes(app)

    return app
