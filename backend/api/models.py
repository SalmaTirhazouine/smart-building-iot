from django.db import models


class RoomSensorReading(models.Model):
    ROOM_CHOICES = (
        ("salon", "Salon"),
        ("cuisine", "Cuisine"),
        ("chambre_parentale", "Chambre parentale"),
        ("chambre_enfant", "Chambre enfant"),
        ("bureau", "Bureau"),
    )

    room_id = models.CharField(max_length=64, choices=ROOM_CHOICES, db_index=True)
    temperature = models.FloatField()
    humidity = models.FloatField()
    presence = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True, db_index=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.room_id} | {self.temperature}C | {self.humidity}%"
