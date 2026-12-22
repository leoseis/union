from rest_framework.permissions import BasePermission

class HasFortressAPIKey(BasePermission):

    message = "A valid API key is required."

    def has_permission(self, request, view):

        return request.headers.get("X-API-Key") == "fortress-123"