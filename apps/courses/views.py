from .models import Course
from .serializers import CourseCreateSerializer, CourseSerializer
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
