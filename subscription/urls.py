from django.urls import path
from . import views

urlpatterns = [
    path('status/', views.subscription_status),
    path('manage/', views.manage_subscription),
    path('webhook/', views.stripe_webhook),
]
