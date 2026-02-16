from django.urls import path, include
from .views import (
    CourseDetailAPIView,
    CourseListCreateAPIView,
    LessonListCreateAPIView,
    LessonDetailAPIView,
    CourseEnrollAPIView,
    MyEnrolledCoursesAPIView,
    CompleteLessonAPIView,
)


urlpatterns = [
    path("", CourseListCreateAPIView.as_view()),
    path("mycourses/", MyEnrolledCoursesAPIView.as_view(), name="my-enrolled-courses"),
    path("<int:pk>", CourseDetailAPIView.as_view()),
    path(
        "<int:course_pk>/lessons/",
        LessonListCreateAPIView.as_view(),
        name="course-lessons",
    ),
    path(
        "<int:course_pk>/lessons/<int:order>/",
        LessonDetailAPIView.as_view(),
        name="course-lessons",
    ),
    path("<int:course_pk>/reviews/", include("apps.reviews.urls")),
    path(
        "<int:course_id>/enroll/", CourseEnrollAPIView.as_view(), name="course-enroll"
    ),
    path(
        "<int:course_id>/lessons/<int:lesson_id>/complete/",
        CompleteLessonAPIView.as_view(),
        name="lesson-complete",
    ),
]
