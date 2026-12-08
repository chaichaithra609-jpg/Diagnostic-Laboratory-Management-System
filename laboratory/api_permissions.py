from rest_framework.permissions import BasePermission

class DLMSRolePermission(BasePermission):
    """Restricts write operations by the user's DLMS role."""
    def has_permission(self, request, view):
        user = request.user
        if not user or not user.is_authenticated:
            return False
        role = "ADMIN" if user.is_superuser else getattr(user, "role", "")
        action = getattr(view, "action", "")
        if action in ("list", "retrieve"):
            return True
        allowed = getattr(view, "write_roles", ("ADMIN", "STAFF"))
        return role in allowed
