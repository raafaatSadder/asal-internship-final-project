from apps.accounts.models import User
from apps.accounts.serializers import UserSerializer, RegisterSerializer
from rest_framework import generics

# from rest_framework.permissions import IsAdminUser


class RetrieveUpdateUserAPIView(generics.RetrieveUpdateAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    lookup_field = "pk"


class CreateUserAPIView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = RegisterSerializer
