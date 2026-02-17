import django_filters
from django.db.models import Avg
from .models import Course


class CourseFilter(django_filters.FilterSet):
    category = django_filters.CharFilter(field_name="category", lookup_expr="iexact")
    instructor = django_filters.NumberFilter(field_name="created_by_id")
    min_rating = django_filters.NumberFilter(method="filter_min_rating")

    class Meta:
        model = Course
        fields = ["category", "instructor", "level"]

    def filter_min_rating(self, queryset, name, value):
        return queryset.annotate(avg_rating=Avg("reviews__rating")).filter(
            avg_rating__gte=value
        )
