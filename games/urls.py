from django.urls import path
from . import views

urlpatterns = [
    path('', views.game_list, name='game_list'),
    path('statistics/', views.statistics, name='statistics'),
    path('<slug:slug>/', views.game_detail, name='game_detail'),
]
