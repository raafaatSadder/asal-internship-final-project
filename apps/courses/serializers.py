from rest_framework import serializers
from .models import Course, Lesson
from apps.enrollments.models import Enrollment, LessonProgress


class CourseSerializer(serializers.ModelSerializer):
    progress = serializers.SerializerMethodField()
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
            "progress",
        )

    def get_progress(self, course):
        request = self.context.get("request")
        user = getattr(request, "user", None)

        # anonymous or not student
        if not user or not user.is_authenticated or not user.is_student():
            return None

        # must be enrolled
        if not Enrollment.objects.filter(student=user, course=course).exists():
            return None

        total_lessons = Lesson.objects.filter(course=course).count()

        completed_lessons = LessonProgress.objects.filter(
            student=user,
            lesson__course=course,
            completed=True,
        ).count()

        percentage = (
            (completed_lessons / total_lessons) * 100 if total_lessons > 0 else 0
        )

        return {
            "total_lessons": total_lessons,
            "completed_lessons": completed_lessons,
            "percentage": round(percentage, 2),
        }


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
    completed = serializers.SerializerMethodField()

    class Meta:
        model = Lesson
        fields = (
            "id",
            "title",
            "description",
            "order",
            "video",
            "document",
            "completed",
        )

    def get_completed(self, lesson):
        request = self.context.get("request")
        user = getattr(request, "user", None)

        if not user or not user.is_authenticated or not user.is_student():
            return False

        return LessonProgress.objects.filter(
            student=user,
            lesson=lesson,
            completed=True,
        ).exists()
