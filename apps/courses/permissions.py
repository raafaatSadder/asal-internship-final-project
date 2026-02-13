from rest_framework.permissions import BasePermission


class IsInstructorOrReadOnly(BasePermission):
    """
    Allow anyone to read (GET), but only instructors to create (POST)
    """

    def has_permission(self, request, view):
        # Allow GET for everyone
        if request.method in ["GET", "HEAD", "OPTIONS"]:
            return True

        # Allow POST (create) only for instructors
        return request.user.is_authenticated and request.user.role == "instructor"
