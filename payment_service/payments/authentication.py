import secrets

from django.conf import settings
from rest_framework.authentication import BaseAuthentication
from rest_framework.exceptions import AuthenticationFailed

class ServiceUser():
    is_authenticated = True

class ServiceSecretAuthentication(BaseAuthentication):
    def authenticate(self, request):
        service_secret=request.headers.get("X-Service-Secret")

        if not service_secret:
            raise AuthenticationFailed("Service secret required")
        
        if not secrets.compare_digest(
            service_secret,
            settings.ORDER_SERVICE_SECRET,
        ):
            raise AuthenticationFailed("Invalid Token")
        
        return (ServiceUser(), None)