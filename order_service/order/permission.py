import uuid
from rest_framework.permissions import BasePermission

class IsOrderOwner(BasePermission):
    def has_object_permission(self, request, view, obj):
        return obj.user_id == uuid.UUID(str(request.user.id)) # request = str - user.id = uuid