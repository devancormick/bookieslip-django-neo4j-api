from django.urls import path
from . import views

urlpatterns = [
    path('summary/', views.bankroll_summary),
    path('record/', views.user_record),
    path('tail/', views.log_tail),
    path('tails/', views.tail_history),
]
