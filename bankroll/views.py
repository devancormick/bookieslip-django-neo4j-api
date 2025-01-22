from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def bankroll_summary(request):
    period = request.query_params.get('period', '30')  # 7 or 30
    # TODO: Neomodel 7-day, 30-day P/L
    return Response({'period_days': int(period), 'pnl': 0, 'summary': {}})


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def user_record(request):
    # TODO: win rate, ROI, streak, by-product breakdown
    return Response({'win_rate': 0, 'roi': 0, 'streak': 0, 'by_product': []})


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def log_tail(request):
    pick_id = request.data.get('pick_id')
    # TODO: Neomodel log followed pick
    return Response({'pick_id': pick_id}, status=201)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def tail_history(request):
    # TODO: Neomodel list user's tails
    return Response({'tails': []})
