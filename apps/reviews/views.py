from django.shortcuts import render

from .models import Review

# from .models import Course, Lesson
from .serializers import ReviewCreateSerializer
from rest_framework import generics


# Create your views here.


class ReviewListCreate(generics.ListCreateAPIView):
    serializer_class = ReviewCreateSerializer

    def get_queryset(self):
        return Review.objects.filter(course_id=self.kwargs["course_pk"])

    def perform_create(self, serializer):
        serializer.save(course_id=self.kwargs["course_pk"], student=self.request.user)


# class LessonListCreateAPIView(generics.ListCreateAPIView):
#     serializer_class = LessonCreateSerializer
#
#     def get_queryset(self):
#         return Lesson.objects.filter(course_id=self.kwargs["course_pk"])
#
#     def perform_create(self, serializer):
#         serializer.save(course_id=self.kwargs["course_pk"])
