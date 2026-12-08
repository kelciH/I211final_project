# Author: Kelci Kempson
# Date: 11/11/26
# File: __init__.py
# Description: initializing the flask application
from flask import Flask, render_template
from extensions import db, login_manager, bcrypt
from database import init_db



def create_app():
    app = Flask(__name__)

    # Development key for form protection and flash messages
    app.secret_key = "personal-finance-tracker-development-key"

    # configure and initialize the SQLite database
    init_db(app)
    login_manager.init_app(app)
    bcrypt.init_app(app)

    # Initialize Flask extensions
    db.init_app(app)

    # Register blueprints
    from .goals import bp as goals_bp
    app.register_blueprint(goals_bp)

    from .place import bp as placebp
    app.register_blueprint(placebp)

    from .categories import bp as categories_bp
    app.register_blueprint(categories_bp)

    from .user import bp as user_bp
    app.register_blueprint(user_bp)

    from .auth import bp as auth_bp
    app.register_blueprint(auth_bp)

    # Use relative imports for all domain exceptions.
    from .goals.goals_exceptions import GoalException
    from .categories.category_exceptions import CategoryException
    from .place.place_exceptions import (
        PlaceException,
        PlaceNotFoundException,
        InvalidPlaceException,
        PlaceInUseException
    )

    @app.errorhandler(403)
    def handle_access_denied(error):
        # Explain why the user's role does not allow an action.
        return render_template("errors/403.html"), 403



    @app.errorhandler(PlaceNotFoundException)
    def handle_place_not_found(error):
        # Show a friendly response when a place does not exist.
        return render_template(
            "errors/place_error.html",
            message=str(error)
        ), 404

    @app.errorhandler(InvalidPlaceException)
    def handle_invalid_place(error):
        # Explain why the submitted information is invalid.
        return render_template(
            "errors/place_error.html",
            message=str(error)
        ), 400

    @app.errorhandler(PlaceInUseException)
    def handle_place_in_use(error):
        # Explain when related records prevent deletion.
        return render_template(
            "errors/place_error.html",
            message=str(error)
        ), 409


    @app.errorhandler(PlaceException)
    @app.errorhandler(GoalException)
    @app.errorhandler(CategoryException)
    @app.errorhandler(500)
    def handle_application_error(error):
        app.logger.error("Page loading failed: %s", error)
        return "We couldn't load this page. Please try again later.", 500

    # Register the homepage route from its separate file.
    from .routes import register_routes
    register_routes(app)

    return app
