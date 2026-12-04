# Author: Fernando Xique
# Date: 12/2/2026
# File: category_form.py
# Description

from flask_wtf import FlaskForm
from wtforms import StringField,SelectField,SubmitField
from wtforms.validators import DataRequired

class CategoryForm(FlaskForm):
    category = StringField('Category', validators=[DataRequired()])
    submit = SubmitField('Submit')