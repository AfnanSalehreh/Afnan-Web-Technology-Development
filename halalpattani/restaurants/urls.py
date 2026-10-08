from django.urls import path
from . import views


urlpatterns = [
    path('', views.home, name='home'),

    path(
    'restaurant/<int:pk>/',
    views.detail,
    name='restaurant_detail',
),
]