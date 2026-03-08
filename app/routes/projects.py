from flask import Blueprint, render_template, redirect, url_for, flash, abort
from flask_login import login_required, current_user
from app.models import Project, Task, User, ProjectMember
from app.forms import ProjectForm, ProjectMemberForm
from app.extenshions import db

projects_bp = Blueprint("projects", __name__)


@projects_bp.route("/projects")
@login_required
def project_list():
    if current_user.role == "admin":
        projects = Project.query.all()
    elif current_user.role == "manager":
        projects = Project.query.filter_by(manager_id=current_user.id).all()
    else:
        # Members see projects they are assigned to
        member_project_ids = [
            pm.project_id
            for pm in ProjectMember.query.filter_by(user_id=current_user.id).all()
        ]
        projects = Project.query.filter(Project.id.in_(member_project_ids)).all()

    return render_template("projects/list.html", projects=projects)


@projects_bp.route("/projects/create", methods=["GET", "POST"])
@login_required
def create_project():
    if current_user.role not in ["admin", "manager"]:
        abort(403)

    form = ProjectForm()

    if form.validate_on_submit():
        project = Project(
            name=form.name.data,
            description=form.description.data,
            manager_id=current_user.id,
            start_date=form.start_date.data,
            deadline=form.deadline.data,
            status=form.status.data,
        )

        db.session.add(project)
        db.session.commit()

        flash("Project created successfully!", "success")
        return redirect(url_for("projects.project_list"))

    return render_template("projects/create.html", form=form)


@projects_bp.route("/projects/<int:id>")
@login_required
def project_detail(id):
    project = Project.query.get_or_404(id)

    # Access control
    if current_user.role == "member":
        is_member = ProjectMember.query.filter_by(
            project_id=id, user_id=current_user.id
        ).first()
        if not is_member:
            abort(403)

    elif current_user.role == "manager" and project.manager_id != current_user.id:
        abort(403)

    tasks = Task.query.filter_by(project_id=id).all()
    members = ProjectMember.query.filter_by(project_id=id).all()
    member_users = [User.query.get(m.user_id) for m in members]

    return render_template(
        "projects/detail.html",
        project=project,
        tasks=tasks,
        members=member_users,
    )


@projects_bp.route("/projects/<int:id>/edit", methods=["GET", "POST"])
@login_required
def edit_project(id):
    project = Project.query.get_or_404(id)

    if current_user.role == "member":
        abort(403)
    if current_user.role == "manager" and project.manager_id != current_user.id:
        abort(403)

    form = ProjectForm(obj=project)

    if form.validate_on_submit():
        project.name = form.name.data
        project.description = form.description.data
        project.start_date = form.start_date.data
        project.deadline = form.deadline.data
        project.status = form.status.data

        db.session.commit()
        flash("Project updated successfully!", "success")
        return redirect(url_for("projects.project_detail", id=id))

    return render_template("projects/create.html", form=form, editing=True, project=project)


@projects_bp.route("/projects/<int:id>/delete", methods=["POST"])
@login_required
def delete_project(id):
    project = Project.query.get_or_404(id)

    if current_user.role not in ["admin"]:
        if current_user.role == "manager" and project.manager_id != current_user.id:
            abort(403)
        elif current_user.role == "member":
            abort(403)

    db.session.delete(project)
    db.session.commit()
    flash("Project deleted successfully!", "success")
    return redirect(url_for("projects.project_list"))


@projects_bp.route("/projects/<int:id>/members", methods=["GET", "POST"])
@login_required
def manage_members(id):
    project = Project.query.get_or_404(id)

    if current_user.role == "member":
        abort(403)
    if current_user.role == "manager" and project.manager_id != current_user.id:
        abort(403)

    form = ProjectMemberForm()

    # Get all members (users with role 'member')
    all_members = User.query.filter_by(role="member").all()
    current_member_ids = [
        pm.user_id for pm in ProjectMember.query.filter_by(project_id=id).all()
    ]
    available_members = [m for m in all_members if m.id not in current_member_ids]
    form.members.choices = [(m.id, m.username) for m in available_members]

    if form.validate_on_submit():
        for user_id in form.members.data:
            pm = ProjectMember(project_id=id, user_id=user_id)
            db.session.add(pm)
        db.session.commit()
        flash("Members added successfully!", "success")
        return redirect(url_for("projects.project_detail", id=id))

    current_members = [User.query.get(uid) for uid in current_member_ids]

    return render_template(
        "projects/members.html",
        project=project,
        form=form,
        current_members=current_members,
    )


@projects_bp.route("/projects/<int:project_id>/members/<int:user_id>/remove", methods=["POST"])
@login_required
def remove_member(project_id, user_id):
    project = Project.query.get_or_404(project_id)

    if current_user.role == "member":
        abort(403)
    if current_user.role == "manager" and project.manager_id != current_user.id:
        abort(403)

    pm = ProjectMember.query.filter_by(project_id=project_id, user_id=user_id).first()
    if pm:
        db.session.delete(pm)
        db.session.commit()
        flash("Member removed from project.", "success")

    return redirect(url_for("projects.manage_members", id=project_id))