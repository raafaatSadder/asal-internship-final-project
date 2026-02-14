from django.urls import path, include
from .views import ReviewListCreate


urlpatterns = [
    path("", ReviewListCreate.as_view()),
]
