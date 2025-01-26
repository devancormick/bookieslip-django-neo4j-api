from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST
from django.utils.decorators import method_decorator
from django.conf import settings


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def subscription_status(request):
    # TODO: free | pro from Stripe/Neo4j
    return Response({'tier': 'free', 'status': 'active'})


@api_view(['GET', 'POST'])
@permission_classes([IsAuthenticated])
def manage_subscription(request):
    if request.method == 'GET':
        return Response({'portal_url': ''})
    # POST: create Stripe customer portal session
    # TODO: Stripe billing portal
    return Response({'url': ''}, status=status.HTTP_200_OK)


@require_POST
@csrf_exempt
def stripe_webhook(request):
    payload = request.body
    sig_header = request.META.get('HTTP_STRIPE_SIGNATURE', '')
    # TODO: stripe.Webhook.construct_event(payload, sig_header, settings.STRIPE_WEBHOOK_SECRET)
    return Response(status=200)
