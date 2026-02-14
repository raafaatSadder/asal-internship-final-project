from django.urls import path, include
from .views import (
    CourseDetailAPIView,
    CourseListCreateAPIView,
    LessonListCreateAPIView,
    LessonDetailAPIView,
)


urlpatterns = [
    path("", CourseListCreateAPIView.as_view()),
    path("<pk>", CourseDetailAPIView.as_view()),
    path(
        "<int:course_pk>/lessons/",
        LessonListCreateAPIView.as_view(),
        name="course-lessons",
    ),
    path(
        "<int:course_pk>/lessons/<int:pk>/",
        LessonDetailAPIView.as_view(),
        name="course-lessons",
    ),
    path("<int:course_pk>/reviews/", include("apps.reviews.urls")),
]
