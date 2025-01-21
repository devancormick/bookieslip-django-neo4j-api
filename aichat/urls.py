from django.urls import path
from . import views

urlpatterns = [
    path('message/', views.send_message),
    path('history/', views.conversation_history),
    path('twin/', views.switch_twin),
    path('personas/', views.available_twins),
]
