# Author: Jacianna Dockery
# Date: 12/02/2026
# File: place_form.py
# Description: Define the form for creating and editing places.
from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField, TextAreaField
from wtforms.validators import DataRequired, Length

class PlaceForm(FlaskForm):
    # Define place name and extra surrounding spaces
    place = StringField("Place Name",
                        validators=[DataRequired(), Length(max=100)],
                        filters=[lambda value: value.strip() if value else ""]
    )

    # Allow an optional description of the place
    description = TextAreaField("Description",
                                validators=[Length(max=500)],
                                filters=[lambda value: value.strip() if value else ""]
    )

    submit = SubmitField("Save Place")
    
class DeletePlaceForm(FlaskForm):
    # Protect the form used to confirm deletion.
    submit = SubmitField("Yes, Delete Place")


