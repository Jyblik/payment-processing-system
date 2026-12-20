from rest_framework.generics import (RetrieveAPIView, CreateAPIView)
from rest_framework_simplejwt.views import TokenObtainPairView

from .models import User
from .serializers import (RegisterSerializer, UserSerializer)
from .authentication import ServiceSecretAuthentication

class Register(CreateAPIView):
    serializer_class=RegisterSerializer

class Login(TokenObtainPairView):
    pass

class Retrieve(RetrieveAPIView):
    queryset=User.objects.all()
    serializer_class=UserSerializer
    authentication_classes=[ServiceSecretAuthentication]