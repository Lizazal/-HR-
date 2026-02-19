from rest_framework.permissions import BasePermission, SAFE_METHODS


class ResumePermission(BasePermission):
    def has_permission(self, request, view):
        user = request.user
        if not user.is_authenticated:
            return False
        if request.method in SAFE_METHODS:
            return user.has_perm("resumes.view_resume")
        elif request.method == "POST":
            return user.has_perm("resumes.add_resume")
        elif request.method in ("PUT", "PATCH"):
            return user.has_perm("resumes.change_resume")
        elif request.method == "DELETE":
            return user.has_perm("resumes.delete_resume")
        return False

    def has_object_permission(self, request, view, obj):
        user = request.user
        if user.is_superuser:
            return True
        if user.has_perm("resumes.view_resume") and not user.has_perm("resumes.change_resume"):
            return request.method in SAFE_METHODS
        if request.method in SAFE_METHODS:
            return True
        return obj.user_id == user.id
