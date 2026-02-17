from .models import Course, Lesson
from .serializers import (
    CourseCreateSerializer,
    CourseSerializer,
    LessonCreateSerializer,
    LessonSerializer,
)
from rest_framework.response import Response
from rest_framework.views import APIView
from django.shortcuts import get_object_or_404
from rest_framework import status, permissions
from django.db.models import Avg
from django_filters import rest_framework as filters
from rest_framework.filters import SearchFilter, OrderingFilter
from rest_framework import generics
from .permissions import (
    IsInstructorOrReadOnly,
    IsInstructorOrEnrolledStudent,
    CanEnrollInCourse,
    CanCompleteLesson,
    IsStudentOnly,
)
from apps.enrollments.models import Enrollment, LessonProgress
from django.utils import timezone
from django_filters.rest_framework import DjangoFilterBackend
from .filters import CourseFilter

# from rest_framework.permissions import IsAdminUser


class CourseListCreateAPIView(generics.ListCreateAPIView):
    queryset = Course.objects.all()
    serializer_class = CourseCreateSerializer
    permission_classes = [IsInstructorOrReadOnly]
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_class = CourseFilter
    search_fields = ["title", "description"]
    ordering_fields = ["created_at", "title"]

    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)


class CourseDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Course.objects.all()
    serializer_class = CourseSerializer
    lookup_field = "pk"
    permission_classes = [IsInstructorOrEnrolledStudent]


class LessonListCreateAPIView(generics.ListCreateAPIView):
    serializer_class = LessonCreateSerializer
    permission_classes = [IsInstructorOrEnrolledStudent]

    def get_queryset(self):
        return Lesson.objects.filter(course_id=self.kwargs["course_pk"])

    def perform_create(self, serializer):
        serializer.save(course_id=self.kwargs["course_pk"])


class LessonDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = LessonSerializer
    permission_classes = [IsInstructorOrEnrolledStudent]

    def get_queryset(self):
        # Get course ID from URL kwargs
        course_id = self.kwargs.get("course_pk")
        return Lesson.objects.filter(course_id=course_id)

    def get_object(self):
        """
        Override get_object to fetch by `order` instead of pk.
        """
        queryset = self.get_queryset()
        order = self.kwargs.get("order")  # URL param
        lesson = generics.get_object_or_404(queryset, order=order)
        # Check permissions
        self.check_object_permissions(self.request, lesson)
        return lesson


class CourseEnrollAPIView(APIView):
    permission_classes = [CanEnrollInCourse]

    def post(self, request, course_id):
        course = get_object_or_404(Course, id=course_id)

        Enrollment.objects.create(student=request.user, course=course)
        return Response(
            {"detail": "Successfully enrolled."},
            status=status.HTTP_201_CREATED,
        )


class MyEnrolledCoursesAPIView(generics.ListAPIView):
    serializer_class = CourseSerializer
    permission_classes = [IsStudentOnly]

    def get_queryset(self):
        return Course.objects.filter(enrollments__student=self.request.user)


class CompleteLessonAPIView(APIView):
    permission_classes = [CanCompleteLesson]

    def post(self, request, course_id, lesson_id):

        lesson = get_object_or_404(
            Lesson,
            order=lesson_id,
            course_id=course_id,
        )

        progress, _ = LessonProgress.objects.get_or_create(
            student=request.user,
            lesson=lesson,
        )

        if not progress.completed:
            progress.completed = True
            progress.completed_at = timezone.now()
            progress.save()

        return Response(
            {"detail": "Lesson marked as completed."},
            status=status.HTTP_200_OK,
        )
