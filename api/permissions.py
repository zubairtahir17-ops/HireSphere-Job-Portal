from rest_framework.permissions import BasePermission


class IsRecruiter(BasePermission):
    """Allow authenticated recruiter accounts and staff users."""
    message = "Recruiter account required."

    def has_permission(self, request, view):
        user = request.user
        return bool(
            user and user.is_authenticated
            and (user.is_staff or getattr(user, "role", None) == "recruiter")
        )
