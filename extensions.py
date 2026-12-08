# Author: Kelci Kempson
# Date: 11/10/26
# File: extentions.py
# Description: the extentions for the final project

from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from flask_bcrypt import Bcrypt

#create the database object
db = SQLAlchemy()

# create login manager object
login_manager = LoginManager()

# create a bcrypt object
bcrypt = Bcrypt()
