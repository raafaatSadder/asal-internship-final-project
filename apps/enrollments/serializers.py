from rest_framework import serializers
from .models import Enrollment, LessonProgress


# class EnrollmentSerializer(serializers.ModelSerializer):
#     completion_percentage = serializers.SerializerMethodField()
#
#     class Meta:
#         model = Enrollment
#         fields = ("id", "course", "enrolled_at", "completion_percentage")
#
#     def get_completion_percentage(self, obj):
#         return obj.completion_percentage()


# class LessonProgressSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = LessonProgress
#         fields = ("lesson", "completed")
