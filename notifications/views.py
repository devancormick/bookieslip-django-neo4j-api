from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def list_notifications(request):
    page = request.query_params.get('page', 1)
    # TODO: Neomodel paginated notifications
    return Response({'results': [], 'page': int(page)})


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def mark_read(request):
    notification_ids = request.data.get('ids', [])
    # TODO: mark as read
    return Response({'marked': notification_ids}, status=status.HTTP_200_OK)


@api_view(['PUT'])
@permission_classes([IsAuthenticated])
def update_preferences(request):
    prefs = request.data
    # TODO: save to user preferences
    return Response(prefs, status=status.HTTP_200_OK)
