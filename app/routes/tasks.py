from flask import Blueprint, render_template, redirect, url_for, flash, abort
from flask_login import login_required, current_user
from app.models import Task, Project, User, ProjectMember
from app.forms import TaskForm, TaskStatusForm
from app.extenshions import db

tasks_bp = Blueprint("tasks", __name__)


@tasks_bp.route("/tasks")
@login_required
def task_list():
    if current_user.role == "admin":
        tasks = Task.query.all()
    elif current_user.role == "manager":
        tasks = Task.query.join(Project).filter(
            Project.manager_id == current_user.id
        ).all()
    else:
        tasks = Task.query.filter_by(assigned_to=current_user.id).all()

    return render_template("tasks/list.html", tasks=tasks)


@tasks_bp.route("/tasks/create/<int:project_id>", methods=["GET", "POST"])
@login_required
def create_task(project_id):
    if current_user.role not in ["admin", "manager"]:
        abort(403)

    project = Project.query.get_or_404(project_id)

    if current_user.role == "manager" and project.manager_id != current_user.id:
        abort(403)

    form = TaskForm()

    # Populate assigned_to choices with project members
    members = ProjectMember.query.filter_by(project_id=project_id).all()
    member_users = [(m.user_id, User.query.get(m.user_id).username) for m in members]
    # Also include the manager
    manager = User.query.get(project.manager_id)
    all_choices = [(manager.id, manager.username)] + member_users
    form.assigned_to.choices = [(0, "-- Select --")] + all_choices

    if form.validate_on_submit():
        assigned = form.assigned_to.data if form.assigned_to.data != 0 else None
        task = Task(
            title=form.title.data,
            description=form.description.data,
            project_id=project_id,
            assigned_to=assigned,
            priority=form.priority.data,
            deadline=form.deadline.data,
            created_by=current_user.id,
        )

        db.session.add(task)
        db.session.commit()

        flash("Task created successfully!", "success")
        return redirect(url_for("projects.project_detail", id=project_id))

    return render_template("tasks/create.html", form=form, project=project)


@tasks_bp.route("/tasks/<int:id>")
@login_required
def task_detail(id):
    task = Task.query.get_or_404(id)

    # Access control
    if current_user.role == "member" and task.assigned_to != current_user.id:
        abort(403)
    if current_user.role == "manager":
        project = Project.query.get(task.project_id)
        if project.manager_id != current_user.id:
            abort(403)

    return render_template("tasks/detail.html", task=task)


@tasks_bp.route("/tasks/update/<int:id>", methods=["GET", "POST"])
@login_required
def update_task(id):
    task = Task.query.get_or_404(id)

    # Allow admin, manager of the project, and the assigned member
    if current_user.role == "member" and current_user.id != task.assigned_to:
        abort(403)
    if current_user.role == "manager":
        project = Project.query.get(task.project_id)
        if project.manager_id != current_user.id:
            abort(403)

    form = TaskStatusForm(obj=task)

    if form.validate_on_submit():
        task.status = form.status.data
        db.session.commit()

        flash("Task status updated successfully!", "success")
        return redirect(url_for("tasks.task_list"))

    return render_template("tasks/update.html", form=form, task=task)


@tasks_bp.route("/tasks/<int:id>/delete", methods=["POST"])
@login_required
def delete_task(id):
    task = Task.query.get_or_404(id)

    if current_user.role not in ["admin", "manager"]:
        abort(403)
    if current_user.role == "manager":
        project = Project.query.get(task.project_id)
        if project.manager_id != current_user.id:
            abort(403)

    db.session.delete(task)
    db.session.commit()
    flash("Task deleted successfully!", "success")
    return redirect(url_for("tasks.task_list"))
