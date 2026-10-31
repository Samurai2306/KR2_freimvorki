from django.urls import path
from . import views

urlpatterns = [
    path('', views.arena_list, name='arena_list'),
]
