from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def streak_status(request):
    # TODO: daily login tracking
    return Response({'current_streak': 0, 'last_login_date': None})


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def claim_daily_xp(request):
    # TODO: grant daily XP once per day
    return Response({'xp_claimed': 0}, status=status.HTTP_200_OK)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def xp_level_progress(request):
    # TODO: total XP, level, progress to next
    return Response({'xp': 0, 'level': 1, 'progress_pct': 0})
