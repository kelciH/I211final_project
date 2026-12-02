# Author: Jacianna Dockery
# Date: 12/02/2026
# File: place_dependencies.py
# Description: Map existing records that can prevent place deletion.

from extensions import db


class PlaceEarningReference(db.Model):
    __tablename__ = "earning"

    earning_id = db.Column(db.Integer, primary_key=True)
    amount = db.Column(db.Integer)
    place_id = db.Column(db.Integer)
    how_often = db.Column(db.Text)


class PlaceTransactionReference(db.Model):
    __tablename__ = "transactions"

    transaction_id = db.Column(db.Integer, primary_key=True)
    amount = db.Column(db.Integer)
    place_id = db.Column(db.Text)
    category_id = db.Column(db.Integer)
