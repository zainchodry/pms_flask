from flask_wtf import FlaskForm
from wtforms import (
    StringField,
    PasswordField,
    TextAreaField,
    SelectField,
    DateField,
    SubmitField,
    SelectMultipleField
)
from wtforms.validators import DataRequired, Email, Length, EqualTo

class RegisterForm(FlaskForm):

    username = StringField(
        "Username",
        validators=[DataRequired(), Length(min=3, max=100)]
    )

    email = StringField(
        "Email",
        validators=[DataRequired(), Email()]
    )

    password = PasswordField(
        "Password",
        validators=[DataRequired(), Length(min=6)]
    )
    confirm_password = PasswordField(
        "Confirm Password",
        validators=[DataRequired(), EqualTo("password")]
    )

    role = SelectField(
        "Role",
        choices=[
            ("admin", "Admin"),
            ("manager", "Manager"),
            ("member", "Member")
        ],
        validators=[DataRequired()]
    )

    submit = SubmitField("Register")

class LoginForm(FlaskForm):

    email = StringField(
        "Email",
        validators=[DataRequired(), Email()]
    )

    password = PasswordField(
        "Password",
        validators=[DataRequired()]
    )

    submit = SubmitField("Login")

class ProjectForm(FlaskForm):

    name = StringField(
        "Project Name",
        validators=[DataRequired()]
    )

    description = TextAreaField(
        "Description"
    )

    start_date = DateField(
        "Start Date",
        format="%Y-%m-%d"
    )

    deadline = DateField(
        "Deadline",
        format="%Y-%m-%d"
    )

    status = SelectField(
        "Status",
        choices=[
            ("active", "Active"),
            ("completed", "Completed")
        ]
    )

    submit = SubmitField("Create Project")

class ProjectMemberForm(FlaskForm):

    members = SelectMultipleField(
        "Select Members",
        coerce=int
    )

    submit = SubmitField("Add Members")

class TaskForm(FlaskForm):

    title = StringField(
        "Task Title",
        validators=[DataRequired()]
    )

    description = TextAreaField(
        "Task Description"
    )

    priority = SelectField(
        "Priority",
        choices=[
            ("low", "Low"),
            ("medium", "Medium"),
            ("high", "High")
        ],
        validators=[DataRequired()]
    )

    deadline = DateField(
        "Deadline",
        format="%Y-%m-%d"
    )

    assigned_to = SelectField(
        "Assign To",
        coerce=int
    )

    submit = SubmitField("Create Task")

class TaskStatusForm(FlaskForm):

    status = SelectField(
        "Task Status",
        choices=[
            ("todo", "To Do"),
            ("in_progress", "In Progress"),
            ("completed", "Completed")
        ]
    )

    submit = SubmitField("Update Status")

class CommentForm(FlaskForm):

    comment = TextAreaField(
        "Write Comment",
        validators=[DataRequired()]
    )

    submit = SubmitField("Add Comment")