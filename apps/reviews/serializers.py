from rest_framework import serializers
from .models import Review


class ReviewCreateSerializer(serializers.ModelSerializer):
    course = serializers.CharField(source="course.title", read_only=True)
    student = serializers.CharField(source="student.username", read_only=True)

    class Meta:
        model = Review
        fields = ("course", "student", "rating", "comment")

    def validate(self, attrs):
        user = self.context["request"].user
        course_id = self.context["view"].kwargs["course_pk"]

        if Review.objects.filter(student=user, course_id=course_id).exists():
            raise serializers.ValidationError("You have already reviewed this course.")

        return attrs


#
#
# class LessonSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = Lesson
#         fields = (
#             "id",
#             "title",
#             "description",
#             "order",
#             "video",
#             "document",
#         )
