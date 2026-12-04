# Personal Finance Tracker
### This is the final project for I211.

**Team Member Contributions for Phase 4:**

Kelci:
  - added create/edit/delete for the goals page
  - edited the documentation
  - edited the README file
  - helped get the project to completion

Jacianna:
Phase 4 Contributions:
- Added create, edit, and delete features to the Places page place_manager.py.
- Created forms and templates for adding places, editing existing information, and confirming deletion.
- Added form validation and checks that prevent deleting places connected to categories, transactions, or earning records.
- Connected the features through the Places routes and controller while keeping the existing search working.
- Styled the Add Place, Edit, and Delete buttons to match the website.

How to Test My Features:
- Open /places/ and search by place name or description.
- Check the Categories column to see each place's related categories.
- Click Add Place and save a temporary record.
- Click Edit to change that record's information.
- Click Delete and test both Cancel and confirmation.
- Try deleting a place connected to another record. An explanatory message should appear, and the place should
remain.

Fernando:
- Added the sorting feature to goals page
- Worked with team to finish project
- Implemented add, edit, and delete features to categories page

**Instructions for Installing Dependencies:**
- Install SQLAlchemy using the button provided by PyCharm or 'pip install sqlalchemy'

**Features Implemented and How to Test Them (Include URLs):**
- Run the main.py file and open the link on your local 5000 port

**Notes for Instructor and TA:**
- Open a Flask application
- Make sure the database is linked before running project

Corrections for Phase 3:
- Added a Categories column to the Places page at /places/. It displays related data through the Place.categories ORM relationship.
- Clarified that a place's description explains the type of location, while its category explains how spending is grouped. For example, Bookstore is a description, while Fun is a spending category.
- Updated get_places() to load related categories using selectinload().
- Added centralized Places error handlers in app/__init__.py for invalid input, missing records, and records that cannot be deleted because they are in use. These handlers display errors/place_error.html with helpful messages.
- Kept database queries and data changes in the manager layer and routes in a separate routes.py file.
- added try/except to goals functions and updated code


