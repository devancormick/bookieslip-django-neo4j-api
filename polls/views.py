from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def create_poll(request):
    question = request.data.get('question')
    options = request.data.get('options', [])
    # TODO: Neomodel create poll
    return Response({'question': question, 'options': options}, status=status.HTTP_201_CREATED)


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def vote_poll(request, pk):
    option_id = request.data.get('option_id')
    # TODO: Neomodel record vote
    return Response({'poll_id': pk, 'option_id': option_id}, status=status.HTTP_201_CREATED)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def poll_results(request, pk):
    # TODO: Neomodel aggregate votes
    return Response({'poll_id': pk, 'results': []})
