from django.urls import path
from . import views

urlpatterns = [
    path("members/", views.members_list),
    path("coaches/", views.coaches_list),
    path("sports/", views.sports_list),
    path("subscriptions/", views.subscriptions_list),
    path("bookings/", views.bookings_list),
]