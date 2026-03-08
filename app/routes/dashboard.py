from flask import Blueprint, render_template, abort
from flask_login import login_required, current_user
from app.models import Project, Task, User, Notification

dashboard_bp = Blueprint("dashboard", __name__)


@dashboard_bp.route("/admin/dashboard")
@login_required
def admin_dashboard():
    if current_user.role != "admin":
        abort(403)

    projects = Project.query.all()
    tasks = Task.query.all()
    users = User.query.all()

    # Stats
    total_projects = len(projects)
    total_tasks = len(tasks)
    total_users = len(users)
    completed_tasks = len([t for t in tasks if t.status == "completed"])
    pending_tasks = len([t for t in tasks if t.status == "todo"])
    in_progress_tasks = len([t for t in tasks if t.status == "in_progress"])

    return render_template(
        "dashboard/admin_dashboard.html",
        projects=projects,
        tasks=tasks,
        users=users,
        total_projects=total_projects,
        total_tasks=total_tasks,
        total_users=total_users,
        completed_tasks=completed_tasks,
        pending_tasks=pending_tasks,
        in_progress_tasks=in_progress_tasks,
    )


@dashboard_bp.route("/manager/dashboard")
@login_required
def manager_dashboard():
    if current_user.role != "manager":
        abort(403)

    projects = Project.query.filter_by(manager_id=current_user.id).all()
    tasks = Task.query.join(Project).filter(Project.manager_id == current_user.id).all()

    total_projects = len(projects)
    total_tasks = len(tasks)
    completed_tasks = len([t for t in tasks if t.status == "completed"])
    pending_tasks = len([t for t in tasks if t.status == "todo"])
    in_progress_tasks = len([t for t in tasks if t.status == "in_progress"])

    return render_template(
        "dashboard/manager_dashboard.html",
        projects=projects,
        tasks=tasks,
        total_projects=total_projects,
        total_tasks=total_tasks,
        completed_tasks=completed_tasks,
        pending_tasks=pending_tasks,
        in_progress_tasks=in_progress_tasks,
    )


@dashboard_bp.route("/member/dashboard")
@login_required
def member_dashboard():
    if current_user.role != "member":
        abort(403)

    tasks = Task.query.filter_by(assigned_to=current_user.id).all()

    total_tasks = len(tasks)
    completed_tasks = len([t for t in tasks if t.status == "completed"])
    pending_tasks = len([t for t in tasks if t.status == "todo"])
    in_progress_tasks = len([t for t in tasks if t.status == "in_progress"])

    return render_template(
        "dashboard/member_dashboard.html",
        tasks=tasks,
        total_tasks=total_tasks,
        completed_tasks=completed_tasks,
        pending_tasks=pending_tasks,
        in_progress_tasks=in_progress_tasks,
    )
