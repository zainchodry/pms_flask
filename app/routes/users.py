from flask import Blueprint, render_template, redirect, url_for, flash, abort
from flask_login import login_required, current_user
from app.models import User
from app.forms import RegisterForm
from app.extenshions import db
from werkzeug.security import generate_password_hash

users_bp = Blueprint("users", __name__)


@users_bp.route("/users")
@login_required
def users_list():
    if current_user.role != "admin":
        abort(403)

    users = User.query.all()
    return render_template("users/list.html", users=users)


@users_bp.route("/users/create", methods=["GET", "POST"])
@login_required
def create_user():
    if current_user.role != "admin":
        abort(403)

    form = RegisterForm()

    if form.validate_on_submit():
        existing_user = User.query.filter_by(email=form.email.data).first()
        if existing_user:
            flash("Email already registered.", "danger")
            return redirect(url_for("users.create_user"))

        user = User(
            username=form.username.data,
            email=form.email.data,
            password=generate_password_hash(form.password.data),
            role=form.role.data,
        )

        db.session.add(user)
        db.session.commit()

        flash("User created successfully!", "success")
        return redirect(url_for("users.users_list"))

    return render_template("users/create.html", form=form)


@users_bp.route("/users/<int:id>/delete", methods=["POST"])
@login_required
def delete_user(id):
    if current_user.role != "admin":
        abort(403)

    user = User.query.get_or_404(id)

    if user.id == current_user.id:
        flash("You cannot delete your own account.", "danger")
        return redirect(url_for("users.users_list"))

    db.session.delete(user)
    db.session.commit()
    flash("User deleted successfully!", "success")
    return redirect(url_for("users.users_list"))


@users_bp.route("/profile")
@login_required
def profile():
    return render_template("profile.html")