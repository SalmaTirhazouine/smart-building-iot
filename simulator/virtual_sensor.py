import argparse
import json
import random
import time
import urllib.error
import urllib.request
from datetime import datetime

ROOMS = [
    "salon",
    "cuisine",
    "chambre_parentale",
    "chambre_enfant",
    "bureau",
]


def generate_payload(room_id):
    temperature = round(random.uniform(17.0, 30.0), 1)
    humidity = round(random.uniform(30.0, 70.0), 1)
    presence = random.random() > 0.4
    return {
        "room_id": room_id,
        "temperature": temperature,
        "humidity": humidity,
        "presence": presence,
    }


def run_simulation(api_url, interval_seconds):
    print(f"[{datetime.now().isoformat()}] Simulation start -> {api_url}")
    while True:
        for room_id in ROOMS:
            payload = generate_payload(room_id)
            try:
                data = json.dumps(payload).encode("utf-8")
                req = urllib.request.Request(
                    api_url,
                    data=data,
                    method="POST",
                    headers={"Content-Type": "application/json"},
                )
                with urllib.request.urlopen(req, timeout=3) as response:
                    if response.status < 200 or response.status >= 300:
                        raise urllib.error.HTTPError(
                            api_url, response.status, "HTTP error", response.headers, None
                        )
                print(
                    f"[{datetime.now().isoformat()}] {room_id}: "
                    f"T={payload['temperature']}C H={payload['humidity']}% "
                    f"P={payload['presence']}"
                )
            except (urllib.error.URLError, urllib.error.HTTPError) as exc:
                print(f"[{datetime.now().isoformat()}] Erreur {room_id}: {exc}")

        time.sleep(interval_seconds)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Capteur virtuel IoT multi-piece.")
    parser.add_argument(
        "--api-url",
        default="http://127.0.0.1:8000/api/readings/",
        help="URL de l'endpoint backend pour recevoir les mesures.",
    )
    parser.add_argument(
        "--interval",
        type=int,
        default=5,
        help="Intervalle en secondes entre deux cycles de mesures.",
    )
    args = parser.parse_args()

    run_simulation(api_url=args.api_url, interval_seconds=args.interval)
