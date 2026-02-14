from .models import Course, Lesson
from .serializers import (
    CourseCreateSerializer,
    CourseSerializer,
    LessonCreateSerializer,
    LessonSerializer,
)
from rest_framework import generics
from .permissions import IsInstructorOrReadOnly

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
    # lookup_url_kwarg = "lesson_pk"
