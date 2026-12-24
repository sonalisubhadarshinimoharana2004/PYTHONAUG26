from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Artist
from .serializers import ArtistSerializer


# CREATE ARTIST
@api_view(['POST'])
def create_artist(request):
    serializer = ArtistSerializer(data=request.data)

    if serializer.is_valid():
        serializer.save()
        return Response({
            "message": "Artist created successfully",
            "data": serializer.data
        }, status=status.HTTP_201_CREATED)

    return Response({
        "message": "Validation failed",
        "errors": serializer.errors
    }, status=status.HTTP_400_BAD_REQUEST)


# GET ALL ARTISTS
@api_view(['GET'])
def get_artists(request):
    artists = Artist.objects.all()
    serializer = ArtistSerializer(artists, many=True)

    return Response({
        "message": "Artists fetched successfully",
        "data": serializer.data
    }, status=status.HTTP_200_OK)


# EDIT ARTIST
@api_view(['PUT'])
def edit_artist(request, id):
    try:
        artist = Artist.objects.get(id=id)

    except Artist.DoesNotExist:
        return Response({
            "message": "Artist not found"
        }, status=status.HTTP_404_NOT_FOUND)

    serializer = ArtistSerializer(
        artist,
        data=request.data,
        partial=True
    )

    if serializer.is_valid():
        serializer.save()
        return Response({
            "message": "Artist updated successfully",
            "data": serializer.data
        }, status=status.HTTP_200_OK)

    return Response({
        "message": "Validation failed",
        "errors": serializer.errors
    }, status=status.HTTP_400_BAD_REQUEST)


# DELETE ARTIST
@api_view(['DELETE'])
def delete_artist(request, id):
    try:
        artist = Artist.objects.get(id=id)

    except Artist.DoesNotExist:
        return Response({
            "message": "Artist not found"
        }, status=status.HTTP_404_NOT_FOUND)

    artist.delete()

    return Response({
        "message": "Artist deleted successfully"
    }, status=status.HTTP_200_OK)
