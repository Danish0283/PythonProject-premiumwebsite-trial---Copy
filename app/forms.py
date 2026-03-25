from wtforms import StringField, PasswordField, TextAreaField, IntegerField, SelectField, SubmitField, EmailField, BooleanField
from wtforms.validators import DataRequired, Email, Length, ValidationError, NumberRange
from flask_wtf import FlaskForm
from flask_wtf.file import FileField, FileAllowed

class MenuCategoryForm(FlaskForm):
    """Menu category form for admin"""
    name = StringField('Category Name', validators=[DataRequired(), Length(min=2, max=100)])
    description = TextAreaField('Description', validators=[Length(max=255)])
    icon = StringField('Font Awesome Icon', validators=[Length(max=50)], render_kw={'placeholder': 'e.g., fas fa-pizza-slice'})
    display_order = IntegerField('Display Order', validators=[NumberRange(min=0)], default=0)
    submit = SubmitField('Save Category')

class ContactForm(FlaskForm):
    """Contact form"""
    name = StringField('Name', validators=[DataRequired(), Length(min=2, max=100)])
    email = EmailField('Email', validators=[DataRequired(), Email()])
    phone = StringField('Phone', validators=[Length(min=0, max=20)])
    message = TextAreaField('Message', validators=[DataRequired(), Length(min=5, max=1000)])
    submit = SubmitField('Send Message')

class TableBookingForm(FlaskForm):
    """Table booking form"""
    name = StringField('Name', validators=[DataRequired(), Length(min=2, max=100)])
    email = EmailField('Email', validators=[DataRequired(), Email()])
    phone = StringField('Phone', validators=[DataRequired(), Length(min=10, max=20)])
    guests = IntegerField('Number of Guests', validators=[DataRequired(), NumberRange(min=1, max=20)])
    date = StringField('Date', validators=[DataRequired()])
    time = StringField('Time', validators=[DataRequired()])
    special_requests = TextAreaField('Special Requests', validators=[Length(max=500)])
    submit = SubmitField('Book Table')

class MenuItemForm(FlaskForm):
    """Menu item form for admin"""
    name = StringField('Item Name', validators=[DataRequired(), Length(min=2, max=100)])
    category_id = SelectField('Category', coerce=int, validators=[DataRequired()])
    description = TextAreaField('Description', validators=[Length(max=500)])
    price = StringField('Price', validators=[DataRequired()])
    image = FileField('Upload Image', validators=[FileAllowed(['jpg', 'jpeg', 'png', 'gif', 'webp'], 'Images only!')])
    is_featured = BooleanField('Featured Item')
    submit = SubmitField('Save Menu Item')

class GalleryUploadForm(FlaskForm):
    """Gallery upload form for admin"""
    title = StringField('Title', validators=[Length(max=100)])
    description = TextAreaField('Description', validators=[Length(max=500)])
    image_type = SelectField('Type', choices=[('interior', 'Interior'), ('food', 'Food'), ('ambiance', 'Ambiance')], validators=[DataRequired()])
    image = FileField('Upload Image', validators=[DataRequired(), FileAllowed(['jpg', 'jpeg', 'png', 'gif', 'webp'], 'Images only!')])
    submit = SubmitField('Upload Image')

class AdminLoginForm(FlaskForm):
    """Admin login form"""
    username = StringField('Username', validators=[DataRequired(), Length(min=3, max=80)])
    password = PasswordField('Password', validators=[DataRequired(), Length(min=6)])
    submit = SubmitField('Login')


