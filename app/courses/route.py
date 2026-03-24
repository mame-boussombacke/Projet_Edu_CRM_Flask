

from flask import Blueprint, render_template, request, redirect, url_for, flash

from app.services import course_service
from app.services import student_service
from app.services import teacher_service

courses_bp = Blueprint(
    "courses",
    __name__,
    url_prefix="/courses",
    template_folder="../../templates",
)


@courses_bp.route("/")
def list_courses():
    all_courses  = course_service.list_courses()
    all_teachers = teacher_service.list_teachers()
    all_students = student_service.list_students()

    teachers_map = {t["id"]: t for t in all_teachers}
    students_map = {s["id"]: s for s in all_students}

    return render_template(
        "courses/list.html",
        courses=all_courses,
        teachers_map=teachers_map,
        students_map=students_map,
    )



@courses_bp.route("/create", methods=["GET", "POST"])
def create_course():
    teachers = teacher_service.list_teachers()  

    if request.method == "POST":
        title      = request.form.get("title", "").strip()
        teacher_id = request.form.get("teacher_id", "").strip()

        try:
            course_service.add_course(title, teacher_id)
            flash(f"Cours « {title} » créé avec succès !", "success")
            return redirect(url_for("courses.list_courses"))
        except ValueError as e:
            flash(str(e), "danger")

    return render_template("courses/create.html", teachers=teachers)


@courses_bp.route("/delete/<int:course_id>", methods=["POST"])
def delete_course(course_id):
    deleted = course_service.delete_course(course_id)
    if deleted:
        flash("Cours supprimé avec succès.", "success")
    else:
        flash("Cours introuvable.", "warning")
    return redirect(url_for("courses.list_courses"))

@courses_bp.route("/<int:course_id>")
def detail_course(course_id):
    course = course_service.get_course_by_id(course_id)
    if course is None:
        flash("Cours introuvable.", "warning")
        return redirect(url_for("courses.list_courses"))

    teacher         = teacher_service.get_teacher_by_id(course["teacher_id"])
    enrolled        = [student_service.get_student_by_id(sid)
                    for sid in course["student_ids"]]
    all_students    = student_service.list_students()
    not_enrolled    = [s for s in all_students
                    if s["id"] not in course["student_ids"]]

    return render_template(
        "courses/detail.html",
        course=course,
        teacher=teacher,
        enrolled=enrolled,
        not_enrolled=not_enrolled,
    )

@courses_bp.route("/<int:course_id>/assign", methods=["POST"])
def assign_student(course_id):
    student_id = request.form.get("student_id", "").strip()

    if not student_id:
        flash("Veuillez sélectionner un étudiant.", "warning")
        return redirect(url_for("courses.detail_course", course_id=course_id))

    try:
        result = course_service.assign_student_to_course(course_id, student_id)
        if result:
            flash("Étudiant inscrit au cours avec succès.", "success")
        else:
            flash("Cet étudiant est déjà inscrit à ce cours.", "info")
    except ValueError as e:
        flash(str(e), "danger")

    return redirect(url_for("courses.detail_course", course_id=course_id))

@courses_bp.route("/<int:course_id>/remove/<int:student_id>", methods=["POST"])
def remove_student(course_id, student_id):
    try:
        result = course_service.remove_student_from_course(course_id, student_id)
        if result:
            flash("Étudiant retiré du cours.", "success")
        else:
            flash("Cet étudiant n'était pas inscrit.", "info")
    except ValueError as e:
        flash(str(e), "danger")

    return redirect(url_for("courses.detail_course", course_id=course_id))
