from rest_framework import serializers
from .models import Course, Lesson


class CourseSerializer(serializers.ModelSerializer):
    lessons = serializers.SlugRelatedField(
        many=True, read_only=True, slug_field="title"
    )
    instructor = serializers.StringRelatedField(source="created_by")
    average_rating = serializers.FloatField(read_only=True)

    class Meta:
        model = Course
        fields = (
            "id",
            "title",
            "description",
            "category",
            "level",
            "instructor",
            "average_rating",
            "created_at",
            "lessons",
        )


class CourseCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Course
        fields = ("title", "description", "category", "level")


class LessonCreateSerializer(serializers.ModelSerializer):
    course = serializers.CharField(source="course.title", read_only=True)

    class Meta:
        model = Lesson
        fields = (
            "course",
            "title",
            "description",
            "order",
            "video",
            "document",
        )


class LessonSerializer(serializers.ModelSerializer):
    class Meta:
        model = Lesson
        fields = (
            "id",
            "title",
            "description",
            "order",
            "video",
            "document",
        )
