import { useEffect, useMemo, useState } from "react";

const API_BASE = "http://127.0.0.1:8000/api";
const HOUSE_IMAGE_URL = "/house-bg.png";
const ROOM_DETAILS_BACKGROUNDS = {
  chambre_parentale: "/room-chambre-parentale.png",
  salon: "/room-salon.png",
  chambre_enfant: "/room-chambre-enfant.png",
  bureau: "/room-bureau.png",
  cuisine: "/room-cuisine.png",
};

const ROOM_LAYOUT = [
  { id: "chambre_parentale", label: "Chambre parentale", x: 67, y: 12, w: 26, h: 13 },
  { id: "salon", label: "Salon", x: 61, y: 29, w: 29, h: 12 },
  { id: "chambre_enfant", label: "Chambre enfant", x: 60, y: 45, w: 30, h: 12 },
  { id: "bureau", label: "Bureau", x: 60, y: 61, w: 30, h: 12 },
  { id: "cuisine", label: "Cuisine", x: 60, y: 77, w: 30, h: 12 },
];

function formatDate(isoString) {
  if (!isoString) {
    return "Aucune mesure";
  }
  return new Date(isoString).toLocaleString("fr-FR");
}

function statusColor(status) {
  if (status === "chaud") {
    return "#ff7a7a";
  }
  if (status === "froid") {
    return "#82b1ff";
  }
  return "#84f7b8";
}

export default function App() {
  const [roomMetrics, setRoomMetrics] = useState({});
  const [selectedRoom, setSelectedRoom] = useState("salon");
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  const selectedRoomData = useMemo(
    () => roomMetrics[selectedRoom] ?? null,
    [roomMetrics, selectedRoom]
  );
  const detailsCardBackground = ROOM_DETAILS_BACKGROUNDS[selectedRoom];

  useEffect(() => {
    let cancelled = false;

    async function fetchLatest() {
      try {
        const response = await fetch(`${API_BASE}/rooms/latest/`);
        if (!response.ok) {
          throw new Error("Erreur API");
        }
        const payload = await response.json();

        if (cancelled) {
          return;
        }

        const map = {};
        payload.rooms.forEach((room) => {
          map[room.room_id] = room;
        });

        setRoomMetrics(map);
        setError("");
      } catch (_err) {
        if (!cancelled) {
          setError("Impossible de charger les donnees IoT.");
        }
      } finally {
        if (!cancelled) {
          setLoading(false);
        }
      }
    }

    fetchLatest();
    const timer = setInterval(fetchLatest, 3000);

    return () => {
      cancelled = true;
      clearInterval(timer);
    };
  }, []);

  return (
    <main className="page">
      <section className="house-panel">
        <h1>Smart Building - Monitoring multi-zones</h1>
        <p>Selectionne une piece sur l image pour voir ses mesures en temps reel.</p>

        <div
          className="house house-image"
          style={{
            backgroundImage: `url("${HOUSE_IMAGE_URL}")`,
          }}
        >
          {ROOM_LAYOUT.map((room) => {
            const data = roomMetrics[room.id];
            const isActive = selectedRoom === room.id;
            return (
              <button
                key={room.id}
                type="button"
                className={`room ${isActive ? "active" : ""}`}
                style={{
                  left: `${room.x}%`,
                  top: `${room.y}%`,
                  width: `${room.w}%`,
                  height: `${room.h}%`,
                  borderColor: data ? statusColor(data.status) : "#4a6580",
                }}
                onClick={() => setSelectedRoom(room.id)}
              >
                <span className="room-name">{room.label}</span>
                <span className="room-mini">
                  {data ? `${data.temperature.toFixed(1)} C` : "N/A"}
                </span>
                <span className="room-ping" />
              </button>
            );
          })}
        </div>
      </section>

      <aside
        className={`details-panel ${detailsCardBackground ? "details-panel-visual" : ""}`}
        style={
          detailsCardBackground
            ? {
                backgroundImage: `url("${detailsCardBackground}")`,
              }
            : undefined
        }
      >
        <h2>Details de la piece</h2>
        <h3>
          {ROOM_LAYOUT.find((room) => room.id === selectedRoom)?.label ?? selectedRoom}
        </h3>

        {loading && <p>Chargement des capteurs...</p>}
        {!loading && error && <p className="error">{error}</p>}

        {!loading && !error && (
          <div className="metrics">
            <div className="metric-row">
              <span>Temperature</span>
              <strong>
                {selectedRoomData ? `${selectedRoomData.temperature.toFixed(1)} C` : "N/A"}
              </strong>
            </div>
            <div className="metric-row">
              <span>Humidite</span>
              <strong>
                {selectedRoomData ? `${selectedRoomData.humidity.toFixed(1)} %` : "N/A"}
              </strong>
            </div>
            <div className="metric-row">
              <span>Presence</span>
              <strong>
                {selectedRoomData
                  ? selectedRoomData.presence
                    ? "Detectee"
                    : "Aucune"
                  : "N/A"}
              </strong>
            </div>
            <div className="metric-row">
              <span>Statut</span>
              <strong
                className="status-pill"
                style={{ backgroundColor: selectedRoomData ? statusColor(selectedRoomData.status) : "#5f7690" }}
              >
                {selectedRoomData ? selectedRoomData.status : "inconnu"}
              </strong>
            </div>
            <div className="updated-at">
              Derniere mesure: {formatDate(selectedRoomData?.created_at)}
            </div>
          </div>
        )}
      </aside>
    </main>
  );
}
