from rest_framework.permissions import BasePermission, SAFE_METHODS

class ReadOnlyOrAdmin(BasePermission):
    """
    Allow any GET/HEAD/OPTIONS.
    Allow POST/PUT/DELETE only for staff users (is_staff).
    """
    def has_permission(self, request, view):
        if request.method in SAFE_METHODS:
            return True
        # Only staff (admin) can write
        return bool(request.user and request.user.is_authenticated and request.user.is_staff)
