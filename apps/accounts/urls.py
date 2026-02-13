from django.urls import path
from .views import RetrieveUpdateUserAPIView, CreateUserAPIView


urlpatterns = [
    path("<pk>", RetrieveUpdateUserAPIView.as_view()),
    path("", CreateUserAPIView.as_view()),
]
