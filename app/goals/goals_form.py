# Author: Kelci Kempson
# Date: 12/2/26
# File: goals_form.py
# Description: the form for goals

from flask_wtf import FlaskForm
from wtforms import (StringField,
                     SelectField,
                     SubmitField)
from wtforms.validators import DataRequired

class GoalForm(FlaskForm):
    goal_type = StringField('Type', validators=[DataRequired()])
    goal_timeframe = SelectField('Timeframe',
                         choices=[('Week', 'Week'), ('Month', 'Month'), ('Year', 'Year')],
                         validators=[DataRequired()])
    goal_amount = StringField('Amount', validators=[DataRequired()])
    submit = SubmitField('Submit')

