from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/auth/', include('users.urls')),
    path('api/picks/', include('picks.urls')),
    path('api/feed/', include('feed.urls')),
    path('api/polls/', include('polls.urls')),
    path('api/ai/', include('aichat.urls')),
    path('api/bankroll/', include('bankroll.urls')),
    path('api/gamification/', include('gamification.urls')),
    path('api/live/', include('live.urls')),
    path('api/notifications/', include('notifications.urls')),
    path('api/subscription/', include('subscription.urls')),
]
