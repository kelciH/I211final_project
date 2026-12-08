# Author: Louie Zhu
# Date: 2/12/2025
# File: user.py
# Description: Define the User model class
from datetime import datetime
from flask_login import UserMixin
from sqlalchemy.orm import Mapped, mapped_column
from extensions import db


# inherit from UserMixin to implement is_authenticated, is_active, is_anonymous, and get_id methods
class User(db.Model, UserMixin):
    __tablename__ = 'users'

    # Map attributes to table columns
    user_id: Mapped[int] = db.Column(db.Integer, primary_key=True)
    fullname: Mapped[str] = db.Column(nullable=False)
    username: Mapped[str] = db.Column(nullable=False, unique=True)
    password: Mapped[str] = db.Column(nullable=False)
    email: Mapped[str] = db.Column(nullable=False, unique=True)
    role: Mapped[str] = db.Column(nullable=False)

    def __init__(self, fullname, email, username, password, role):
        self.fullname = fullname
        self.email = email
        self.username = username
        self.password = password
        self.role = role

    def __repr__(self):
        return f'<User {self.fullname}, {self.email}>'
		
# This method is required to use flask-login
    def get_id(self):
        return str(self.user_id)
