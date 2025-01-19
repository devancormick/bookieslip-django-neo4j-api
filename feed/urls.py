from django.urls import path
from . import views

urlpatterns = [
    path('', views.feed_posts),
    path('create/', views.create_post),
    path('<int:pk>/like/', views.like_post),
    path('<int:pk>/repost/', views.repost_bookmark),
    path('<int:pk>/comments/', views.comments),
    path('stories/', views.stories),
    path('stories/create/', views.create_story),
    path('user/<int:user_id>/', views.user_posts),
]
