# Personal Finance Tracker
### This is the final project for I211.

**Team Member Contributions for Phase 5:**

Kelci:
  - added user registration, login, and logout
  - added to the Phase 5 documentation
  - helped get project to completion

Jacianna:
- implemented role-base access control using the role_required decorator. 
- Restricted create, edit, and delete actions for Places, Goals, and Categories to admin accounts.
- Added a centralized 403 error handler in app/__init__.py and an Access Denied page at app/templates/errors/403.html.

How to Test My Features:
- Open /places/ and search by place name or description.
- Check the Categories column to see each place's related categories.
- Click Add Place and save a temporary record.
- Click Edit to change that record's information.
- Click Delete and test both Cancel and confirmation.
- Try deleting a place connected to another record. An explanatory message should appear, and the place should
remain.

Fernando:
- Assisted in bug-fixing and troubleshooting issues with page loading and displaying proper elements based on authentication.
- Assisted in filling out Phase 5 document
- Helped get project to completion

**Instructions for Installing Dependencies:**
- Install SQLAlchemy using the button provided by PyCharm or 'pip install sqlalchemy'

**Features Implemented and How to Test Them (Include URLs):**
- Role-based access control: Log in as a regular user and open /places/, /goals/, and /categories/. The records should display without Add, Edit, or Delete controls.
- Run the main.py file and open the link on your local 5000 port

**Notes for Instructor and TA:**
- New accounts receive the User role by default. Admin permissions are assigned separately.
- Open a Flask application
- Make sure the database is linked before running project
- Login with: username = trial and password = password; to access Admin status and check the edit/add/delete functions

**Corrections for Phase 4:**
- Added the handle_exceptions function at the bottom of place_manager

[//]: # (Corrections for Phase 3:)

[//]: # (- Added a Categories column to the Places page at /places/. It displays related data through the Place.categories ORM relationship.)

[//]: # (- Clarified that a place's description explains the type of location, while its category explains how spending is grouped. For example, Bookstore is a description, while Fun is a spending category.)

[//]: # (- Updated get_places&#40;&#41; to load related categories using selectinload&#40;&#41;.)

[//]: # (- Added centralized Places error handlers in app/__init__.py for invalid input, missing records, and records that cannot be deleted because they are in use. These handlers display errors/place_error.html with helpful messages.)

[//]: # (- Kept database queries and data changes in the manager layer and routes in a separate routes.py file.)

[//]: # (- added try/except to goals functions and updated code)


