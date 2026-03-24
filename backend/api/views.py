import json

from django.http import HttpResponseBadRequest, JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_GET, require_http_methods

from .models import RoomSensorReading


def compute_status(temperature):
    if temperature < 19:
        return "froid"
    if temperature > 26:
        return "chaud"
    return "confort"


@csrf_exempt
@require_http_methods(["POST", "OPTIONS"])
def create_reading(request):
    if request.method == "OPTIONS":
        return JsonResponse({}, status=200)

    try:
        payload = json.loads(request.body.decode("utf-8"))
    except (TypeError, ValueError):
        return HttpResponseBadRequest("Payload JSON invalide.")

    required_fields = ["room_id", "temperature", "humidity", "presence"]
    missing = [field for field in required_fields if field not in payload]
    if missing:
        return JsonResponse(
            {"error": f"Champs manquants: {', '.join(missing)}"},
            status=400,
        )

    try:
        reading = RoomSensorReading.objects.create(
            room_id=payload["room_id"],
            temperature=float(payload["temperature"]),
            humidity=float(payload["humidity"]),
            presence=bool(payload["presence"]),
        )
    except Exception as exc:  # pragma: no cover - retourne erreur utile pour demo
        return JsonResponse({"error": str(exc)}, status=400)

    return JsonResponse(
        {
            "id": reading.id,
            "room_id": reading.room_id,
            "temperature": reading.temperature,
            "humidity": reading.humidity,
            "presence": reading.presence,
            "status": compute_status(reading.temperature),
            "created_at": reading.created_at.isoformat(),
        },
        status=201,
    )


@require_GET
def latest_readings_by_room(_request):
    rooms = (
        RoomSensorReading.objects.order_by().values_list("room_id", flat=True)
        .distinct()
    )

    data = []
    for room_id in rooms:
        latest = (
            RoomSensorReading.objects.filter(room_id=room_id)
            .order_by("-created_at")
            .first()
        )
        if latest is None:
            continue
        data.append(
            {
                "room_id": latest.room_id,
                "temperature": latest.temperature,
                "humidity": latest.humidity,
                "presence": latest.presence,
                "status": compute_status(latest.temperature),
                "created_at": latest.created_at.isoformat(),
            }
        )

    return JsonResponse({"rooms": data})


@require_GET
def room_history(_request, room_id):
    limit = 25
    readings = (
        RoomSensorReading.objects.filter(room_id=room_id)
        .order_by("-created_at")[:limit]
    )

    data = [
        {
            "room_id": reading.room_id,
            "temperature": reading.temperature,
            "humidity": reading.humidity,
            "presence": reading.presence,
            "status": compute_status(reading.temperature),
            "created_at": reading.created_at.isoformat(),
        }
        for reading in readings
    ]
    return JsonResponse({"room_id": room_id, "history": data})
