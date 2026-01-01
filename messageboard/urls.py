from django.urls import path

from .views import messageboard_view

urlpatterns = [
    path('', messageboard_view, name='messageboard'),
]