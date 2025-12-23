from django.urls import path
from . import views

urlpatterns = [
    path('', views.hello_world, name='hello_world'),
    path('api/users/', views.get_all_users, name='get_all_users'),
    path('api/posts/', views.get_all_posts, name='get_all_posts'),
]