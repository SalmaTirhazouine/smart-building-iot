from django.urls import path

from . import views

urlpatterns = [
    path("readings/", views.create_reading, name="create_reading"),
    path("rooms/latest/", views.latest_readings_by_room, name="latest_readings_by_room"),
    path("rooms/<str:room_id>/history/", views.room_history, name="room_history"),
]
