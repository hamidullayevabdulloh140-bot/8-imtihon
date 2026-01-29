from rest_framework import permissions

class IsOwnerOrReadOnly(permissions.BasePermission):
    """
    Faqat event egasi tahrirlay yoki o'chira oladi
    """
    def has_object_permission(self, request, view, obj):
        if request.method in permissions.SAFE_METHODS:
            return True
        
        return obj.owner == request.user

class IsVerifiedUser(permissions.BasePermission):
    """
    Faqat tasdiqlangan userlar event yarata oladi
    """
    def has_permission(self, request, view):
        if request.method == 'POST':
            return request.user.is_authenticated and request.user.is_verified
        return True