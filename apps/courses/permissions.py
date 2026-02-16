from rest_framework.permissions import BasePermission, SAFE_METHODS
from apps.enrollments.models import Enrollment
from apps.courses.models import Course, Lesson


class IsInstructorOrReadOnly(BasePermission):
    """
    Allow anyone to read (GET), but only instructors to create (POST)
    """

    def has_permission(self, request, view):
        # Allow GET for everyone
        if request.method in ["GET", "HEAD", "OPTIONS"]:
            return True

        # Allow POST (create) only for instructors
        return request.user.is_authenticated and (
            request.user.role == "instructor" or request.user.role == "admin"
        )


class IsInstructorOrEnrolledStudent(BasePermission):

    def has_permission(self, request, view):
        user = request.user

        if not user.is_authenticated:
            return False

        if request.method == "POST" and user.role == "student":
            return False

        if user.role == "admin":
            return True

        course_id = view.kwargs.get("course_pk") or view.kwargs.get("pk")
        if not course_id:
            return False

        # Instructor: must be the course creator
        if user.role == "instructor":
            return Course.objects.filter(id=course_id, created_by=user).exists()

        # Student: must be enrolled
        if user.role == "student":
            return Enrollment.objects.filter(course_id=course_id, student=user).exists()

        return False

    def has_object_permission(self, request, view, obj):
        # obj is the Course instance
        user = request.user

        if isinstance(obj, Course):
            course = obj

        elif isinstance(obj, Lesson):
            course = obj.course

        else:
            # Deny access for any other type
            return False

        # Allow the instructor (creator of the course)
        if user.role == "instructor" or user.role == "admin":

            return True

        # Allow enrolled students
        if user.role == "student":
            is_enrolled = Enrollment.objects.filter(
                course=course, student=user
            ).exists()
            if is_enrolled and request.method in SAFE_METHODS:
                return True

        return False


class CanEnrollInCourse(BasePermission):
    """
    Allows only students to enroll in a course
    if they are not already enrolled.
    """

    def has_permission(self, request, view):
        user = request.user

        if not user.is_authenticated:
            return False

        # Only students can enroll
        if not user.is_student():
            return False

        course_id = view.kwargs.get("course_id")
        if not course_id:
            return False

        # Block duplicate enrollment
        return not Enrollment.objects.filter(student=user, course_id=course_id).exists()


class CanCompleteLesson(BasePermission):
    """
    Allows a student to mark a lesson as completed
    only if they are enrolled in the course.
    """

    def has_permission(self, request, view):
        user = request.user

        if not user.is_authenticated:
            return False

        # Only students can complete lessons
        if user.role != "student":
            return False

        course_id = view.kwargs.get("course_id")
        if not course_id:
            return False

        # Must be enrolled in the course
        return Enrollment.objects.filter(
            student=user,
            course_id=course_id,
        ).exists()


class IsStudentOnly(BasePermission):
    """
    Allows access only to students.
    """

    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.role == "student"
