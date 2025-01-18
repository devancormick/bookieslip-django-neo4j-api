from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.response import Response
from rest_framework import status


@api_view(['GET'])
@permission_classes([AllowAny])
def today_picks(request):
    # TODO: Neomodel query for POTD, Dark Horse, Lock, Sharp Line, Total
    return Response({'picks': []})


@api_view(['GET'])
@permission_classes([AllowAny])
def pick_detail(request, pk):
    # TODO: Neomodel get pick by ID with thesis, signals, edge, confidence, matchup
    return Response({'id': pk})


@api_view(['GET'])
@permission_classes([AllowAny])
def pick_history(request):
    date = request.query_params.get('date')
    product_type = request.query_params.get('product_type')
    result = request.query_params.get('result')
    # TODO: filter by date, product_type, result
    return Response({'results': []})


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def vote_pick(request, pk):
    vote_type = request.data.get('vote')  # 'fire' | 'fade'
    # TODO: Neomodel create/update vote relationship
    return Response({'pick_id': pk, 'vote': vote_type}, status=status.HTTP_201_CREATED)


@api_view(['GET'])
@permission_classes([AllowAny])
def vote_tallies(request, pk):
    # TODO: Neomodel aggregate fire/fade counts
    return Response({'pick_id': pk, 'fire': 0, 'fade': 0})
