from django.urls import path
from . import views

urlpatterns = [
    path('streak/', views.streak_status),
    path('xp/claim/', views.claim_daily_xp),
    path('xp/', views.xp_level_progress),
]
