from flask import Blueprint, render_template, redirect, url_for, flash
from flask_login import login_required, current_user
from app.models import TaskComment, Task
from app.forms import CommentForm
from app.extenshions import db

comments_bp = Blueprint("comments", __name__)


@comments_bp.route("/tasks/<int:task_id>/comments", methods=["GET", "POST"])
@login_required
def task_comments(task_id):
    task = Task.query.get_or_404(task_id)
    form = CommentForm()

    if form.validate_on_submit():
        comment = TaskComment(
            comment=form.comment.data,
            task_id=task_id,
            user_id=current_user.id,
        )

        db.session.add(comment)
        db.session.commit()

        flash("Comment added successfully!", "success")
        return redirect(url_for("comments.task_comments", task_id=task_id))

    comments = TaskComment.query.filter_by(task_id=task_id).order_by(
        TaskComment.created_at.desc()
    ).all()

    return render_template(
        "comments/list.html",
        comments=comments,
        form=form,
        task=task,
    )