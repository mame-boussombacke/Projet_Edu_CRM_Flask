
courses = []
_next_id = 1

def _generate_id():
    global _next_id
    course_id = _next_id
    _next_id += 1
    return course_id

def list_courses():
    """Retourne la liste complète des cours."""
    return list(courses)


def get_course_by_id(course_id):
    """Retourne un cours par son id, ou None s'il n'existe pas."""
    for course in courses:
        if course["id"] == int(course_id):
            return course
    return None


def add_course(title, teacher_id):
    """
    Crée un nouveau cours.

    Paramètres
    ----------
    title      : str  — Intitulé du cours
    teacher_id : int  — Identifiant de l'enseignant responsable

    Retourne le cours créé ou lève ValueError si les données sont invalides.
    """
    title = title.strip() if title else ""
    if not title:
        raise ValueError("Le titre du cours est obligatoire.")
    if not teacher_id:
        raise ValueError("Un enseignant doit être assigné au cours.")

    course = {
        "id": _generate_id(),
        "title": title,
        "teacher_id": int(teacher_id),
        "student_ids": [],
    }
    courses.append(course)
    return course


def assign_student_to_course(course_id, student_id):
    """
    Inscrit un étudiant à un cours.

    Paramètres
    ----------
    course_id  : int — Identifiant du cours
    student_id : int — Identifiant de l'étudiant

    Retourne True si l'inscription a réussi, False si déjà inscrit.
    Lève ValueError si le cours n'existe pas.
    """
    course = get_course_by_id(course_id)
    if course is None:
        raise ValueError(f"Cours introuvable (id={course_id}).")

    student_id = int(student_id)
    if student_id in course["student_ids"]:
        return False        # déjà inscrit

    course["student_ids"].append(student_id)
    return True


def remove_student_from_course(course_id, student_id):
    """
    Désinscrit un étudiant d'un cours.

    Retourne True si la désinscription a réussi, False sinon.
    """
    course = get_course_by_id(course_id)
    if course is None:
        raise ValueError(f"Cours introuvable (id={course_id}).")

    student_id = int(student_id)
    if student_id not in course["student_ids"]:
        return False

    course["student_ids"].remove(student_id)
    return True


def delete_course(course_id):
    """
    Supprime un cours par son id.

    Retourne True si supprimé, False si introuvable.
    """
    global courses
    course = get_course_by_id(course_id)
    if course is None:
        return False

    courses = [c for c in courses if c["id"] != int(course_id)]
    return True
