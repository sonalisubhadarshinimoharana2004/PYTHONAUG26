from django.db.models import Q
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.pagination import PageNumberPagination
from rest_framework import status

from .models import Artist
from .serializers import ArtistSerializer


class ArtistPagination(PageNumberPagination):
    page_size = 10
    page_size_query_param = 'page_size'
    max_page_size = 100


class ArtistListAPIView(APIView):

    def get(self, request):

        artists = Artist.objects.all()

        # 1. Search Functionality
        search = request.query_params.get('search')

        if search:
            artists = artists.filter(
                Q(artist_name__icontains=search) |
                Q(email__icontains=search) |
                Q(category__icontains=search)
            )

        # 2. Category Filter
        category = request.query_params.get('category')

        if category:
            artists = artists.filter(category__iexact=category)

        # 3. Availability Filter
        availability = request.query_params.get('is_available')

        if availability is not None:
            if availability.lower() not in ['true', 'false']:
                return Response(
                    {"error": "Enter true or false"},
                    status=status.HTTP_400_BAD_REQUEST
                )

            artists = artists.filter(
                is_available=(availability.lower() == 'true')
            )

        # 4. Salary Range Filter
        min_rate = request.query_params.get('min_rate')
        max_rate = request.query_params.get('max_rate')

        try:
            if min_rate is not None:
                artists = artists.filter(
                    hourly_rate__gte=float(min_rate)
                )

            if max_rate is not None:
                artists = artists.filter(
                    hourly_rate__lte=float(max_rate)
                )

            if (min_rate is not None and max_rate is not None
                    and float(min_rate) > float(max_rate)):
                return Response(
                    {"error": "Minimum rate cannot exceed maximum rate"},
                    status=status.HTTP_400_BAD_REQUEST
                )

        except ValueError:
            return Response(
                {"error": "Enter valid hourly rate"},
                status=status.HTTP_400_BAD_REQUEST
            )

        # 5. Sorting Functionality
        ordering = request.query_params.get(
            'ordering', 'artist_name'
        )

        allowed_fields = [
            'artist_name',
            'hourly_rate',
            'experience',
            'rating'
        ]

        if ordering.lstrip('-') not in allowed_fields:
            return Response(
                {"error": "Invalid sorting field"},
                status=status.HTTP_400_BAD_REQUEST
            )

        artists = artists.order_by(ordering, 'pk')

        # 6. Pagination
        paginator = ArtistPagination()

        result = paginator.paginate_queryset(
            artists, request, view=self
        )

        serializer = ArtistSerializer(result, many=True)

        return paginator.get_paginated_response(serializer.data)
