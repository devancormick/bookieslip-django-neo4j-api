from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def send_message(request):
    message = request.data.get('message')
    # TODO: call AI service, store in Neo4j
    return Response({'response': 'AI response placeholder', 'message': message}, status=status.HTTP_200_OK)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def conversation_history(request):
    # TODO: Neomodel get user's conversation
    return Response({'messages': []})


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def switch_twin(request):
    twin_id = request.data.get('twin_id')
    # TODO: set active AI twin for user
    return Response({'twin_id': twin_id}, status=status.HTTP_200_OK)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def available_twins(request):
    # TODO: list available personas
    return Response({'personas': []})
