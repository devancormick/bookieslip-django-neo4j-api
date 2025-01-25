from django.urls import path
from . import views

urlpatterns = [
    path('', views.list_notifications),
    path('read/', views.mark_read),
    path('preferences/', views.update_preferences),
]
