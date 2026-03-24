from django.test import TestCase
from django.urls import reverse

from .models import RoomSensorReading


class SensorApiTests(TestCase):
    def test_create_reading(self):
        response = self.client.post(
            reverse("create_reading"),
            data={
                "room_id": "salon",
                "temperature": 23.5,
                "humidity": 45.2,
                "presence": True,
            },
            content_type="application/json",
        )
        self.assertEqual(response.status_code, 201)
        self.assertEqual(RoomSensorReading.objects.count(), 1)

    def test_latest_by_room(self):
        RoomSensorReading.objects.create(
            room_id="salon", temperature=21.0, humidity=40.0, presence=False
        )
        RoomSensorReading.objects.create(
            room_id="salon", temperature=24.0, humidity=50.0, presence=True
        )
        RoomSensorReading.objects.create(
            room_id="cuisine", temperature=22.0, humidity=44.0, presence=False
        )

        response = self.client.get(reverse("latest_readings_by_room"))
        self.assertEqual(response.status_code, 200)
        payload = response.json()
        self.assertEqual(len(payload["rooms"]), 2)

    def test_history(self):
        RoomSensorReading.objects.create(
            room_id="bureau", temperature=18.0, humidity=35.0, presence=False
        )
        response = self.client.get(reverse("room_history", kwargs={"room_id": "bureau"}))
        self.assertEqual(response.status_code, 200)
        payload = response.json()
        self.assertEqual(payload["room_id"], "bureau")
        self.assertEqual(len(payload["history"]), 1)
