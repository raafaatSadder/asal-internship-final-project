from django.urls import path
from .views import CourseDetailAPIView, CourseListCreateAPIView


urlpatterns = [
    path("<pk>", CourseDetailAPIView.as_view()),
    path("", CourseListCreateAPIView.as_view()),
]
