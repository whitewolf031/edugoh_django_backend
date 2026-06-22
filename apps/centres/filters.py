import django_filters
from apps.centres.models import EducationCentre


class CentreFilter(django_filters.FilterSet):
    min_price   = django_filters.NumberFilter(field_name="min_price", lookup_expr="lte")
    min_rating  = django_filters.NumberFilter(field_name="avg_rating", lookup_expr="gte")
    status      = django_filters.CharFilter(field_name="status")

    class Meta:
        model = EducationCentre
        fields = ["status", "min_price", "min_rating"]
