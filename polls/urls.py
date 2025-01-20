from django.urls import path
from . import views

urlpatterns = [
    path('', views.create_poll),
    path('<int:pk>/vote/', views.vote_poll),
    path('<int:pk>/results/', views.poll_results),
]
