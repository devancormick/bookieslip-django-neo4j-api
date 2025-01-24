from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response


@api_view(['GET'])
@permission_classes([AllowAny])
def live_feed(request):
    # TODO: recent tails, votes, AI queries from community
    return Response({'activities': []})
