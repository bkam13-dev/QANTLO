from rest_framework.permissions import BasePermission




# Vérifier s'il y a un utilisateur connecté , si oui retourner le rôle de l'utilisateur connecté , si non retourner None
def _get_role(user):
    if not user or not user.is_authenticated:
        return None
    return getattr(user, "role", None) or getattr(getattr(user, "profile", None), "role", None)



class IsStaff(BasePermission):
    def has_permission(self, request, view):
        return _get_role(request.user) in ("STAFF", "MANAGER", "ADMIN" )



class IsManager(BasePermission):
    def has_permission(self, request, view):
        return _get_role(request.user) in ("MANAGER", "ADMIN")



class IsAdmin(BasePermission):
    def has_permission(self, request, view):
        return _get_role(request.user) in ("ADMIN")
    