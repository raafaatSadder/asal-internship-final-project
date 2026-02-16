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
from rest_framework import generics
from .permissions import IsInstructorOrReadOnly
from apps.enrollments.models import Enrollment, LessonProgress
from django.utils import timezone

# from rest_framework.permissions import IsAdminUser


class CourseListCreateAPIView(generics.ListCreateAPIView):
    queryset = Course.objects.all()
    serializer_class = CourseCreateSerializer
    permission_classes = [IsInstructorOrReadOnly]

    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)


class CourseDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Course.objects.all()
    serializer_class = CourseSerializer
    lookup_field = "pk"


class LessonListCreateAPIView(generics.ListCreateAPIView):
    serializer_class = LessonCreateSerializer

    def get_queryset(self):
        return Lesson.objects.filter(course_id=self.kwargs["course_pk"])

    def perform_create(self, serializer):
        serializer.save(course_id=self.kwargs["course_pk"])


class LessonDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Lesson.objects.all()
    serializer_class = LessonSerializer


class CourseEnrollAPIView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request, course_id):
        user = request.user

        if not user.is_student():
            return Response(
                {"detail": "Only students can enroll in courses."},
                status=status.HTTP_403_FORBIDDEN,
            )

        course = get_object_or_404(Course, id=course_id)

        enrollment, created = Enrollment.objects.get_or_create(
            student=user,
            course=course,
        )

        if not created:
            return Response(
                {"detail": "You are already enrolled in this course."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        return Response(
            {"detail": "Successfully enrolled."},
            status=status.HTTP_201_CREATED,
        )


class MyEnrolledCoursesAPIView(generics.ListAPIView):
    serializer_class = CourseSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Course.objects.filter(enrollments__student=self.request.user)


class CompleteLessonAPIView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request, course_id, lesson_id):
        user = request.user

        # must be enrolled
        if not Enrollment.objects.filter(student=user, course_id=course_id).exists():
            return Response(
                {"detail": "You are not enrolled in this course."},
                status=status.HTTP_403_FORBIDDEN,
            )

        lesson = get_object_or_404(
            Lesson,
            id=lesson_id,
            course_id=course_id,
        )

        progress, _ = LessonProgress.objects.get_or_create(
            student=user,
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
