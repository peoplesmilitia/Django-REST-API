from rest_framework.permissions import IsAuthenticated

class IsProjectManager(IsAuthenticated):
    """
    Custom permission to only allow project managers to access certain views.
     Assumes the User model has a 'is_project_manager' boolean field.
    """
    def has_permission(self, request, view):
        if not super().has_permission(request, view):
            return False

        return getattr(request.user, 'role', None) == 'project_manager'