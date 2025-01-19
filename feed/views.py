from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.response import Response
from rest_framework import status


@api_view(['GET'])
@permission_classes([AllowAny])
def feed_posts(request):
    filter_type = request.query_params.get('filter', 'latest')  # trending, latest, wins
    page = request.query_params.get('page', 1)
    # TODO: Neomodel paginated feed
    return Response({'results': [], 'page': int(page)})


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def create_post(request):
    text = request.data.get('text')
    bet_slip = request.data.get('bet_slip')
    pick_card = request.data.get('pick_card')
    poll = request.data.get('poll')
    # TODO: Neomodel create post
    return Response({'text': text}, status=status.HTTP_201_CREATED)


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def like_post(request, pk):
    # TODO: toggle like
    return Response({'post_id': pk, 'liked': True})


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def repost_bookmark(request, pk):
    action = request.data.get('action')  # repost | bookmark
    # TODO: Neomodel
    return Response({'post_id': pk, 'action': action}, status=status.HTTP_201_CREATED)


@api_view(['GET', 'POST'])
@permission_classes([AllowAny])
def comments(request, pk):
    if request.method == 'GET':
        return Response({'comments': []})
    # POST
    if not request.user.is_authenticated:
        return Response(status=status.HTTP_401_UNAUTHORIZED)
    body = request.data.get('body')
    return Response({'post_id': pk, 'body': body}, status=status.HTTP_201_CREATED)


@api_view(['GET'])
@permission_classes([AllowAny])
def stories(request):
    # TODO: time-limited stories
    return Response({'stories': []})


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def create_story(request):
    # TODO: Neomodel create story
    return Response(status=status.HTTP_201_CREATED)


@api_view(['GET'])
@permission_classes([AllowAny])
def user_posts(request, user_id):
    return Response({'user_id': user_id, 'posts': []})
