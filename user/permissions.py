from rest_framework.permissions import BasePermission


class IsAdmin(BasePermission):
    """
    Admin group only
    """

    def has_permission(self, request, view):
        return (
            request.user
            and request.user.is_authenticated
            and request.user.groups.filter(name="Admin").exists()
        )


class IsMember(BasePermission):
    """
    Member group only
    """

    def has_permission(self, request, view):
        return (
            request.user
            and request.user.is_authenticated
            and request.user.groups.filter(name="Member").exists()
        )


class IsAdminOrSelf(BasePermission):
    """
    Object-level permission:

    - Admin → full access
    - Member → access only their own user object
    """

    def has_permission(self, request, view):
        return request.user and request.user.is_authenticated

    def has_object_permission(self, request, view, obj):
        # Admin group → allow all objects
        if request.user.groups.filter(name="Admin").exists():
            return True

        # Self → allow only own user object
        if request.user == obj:
            return True

        if getattr(obj, "user", None) == request.user:
            return True

        return False
