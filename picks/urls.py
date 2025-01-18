from django.urls import path
from . import views

urlpatterns = [
    path('today/', views.today_picks),
    path('<int:pk>/', views.pick_detail),
    path('history/', views.pick_history),
    path('<int:pk>/vote/', views.vote_pick),
    path('<int:pk>/tallies/', views.vote_tallies),
]
