# Smart Building IoT - Multi-zones

Ce projet simule un batiment intelligent avec des capteurs virtuels par piece:

- temperature
- humidite
- presence

Le flux complet:

1. Le script Python (`simulator/virtual_sensor.py`) agit comme capteur virtuel.
2. Le backend Django recoit et stocke les mesures par `room_id`.
3. Le frontend React affiche une maison 2D cliquable et les details de chaque piece.

## Structure

- `backend/` : API Django
- `frontend/` : interface React (Vite)
- `simulator/` : generateur de mesures IoT

## Backend Django

### Lancer le serveur

```bash
cd backend
./venv/Scripts/python.exe manage.py runserver
```

API disponibles:

- `POST /api/readings/` : ajoute une mesure
- `GET /api/rooms/latest/` : derniere mesure de chaque piece
- `GET /api/rooms/<room_id>/history/` : historique par piece

## Frontend React

### Installation et demarrage

```bash
cd frontend
npm install
npm run dev
```

Frontend disponible sur `http://127.0.0.1:5173`.

Note UI:

- L image de fond est maintenant servie en mode partageable via `frontend/public/house-bg.png`.
- Les zones cliquables sont superposees et calibrees pour suivre les pieces visibles sur l image.

## Simulateur Python

```bash
cd simulator
python virtual_sensor.py --api-url http://127.0.0.1:8000/api/readings/ --interval 5
```

Le simulateur envoie automatiquement des mesures pour:

- `salon`
- `cuisine`
- `chambre_parentale`
- `chambre_enfant`
- `bureau`

## Scenario attendu

1. Demarrer Django
2. Demarrer React
3. Lancer le simulateur
4. Cliquer sur une piece dans la maison 2D pour visualiser:
   - temperature
   - humidite
   - presence
   - statut (`confort`, `chaud`, `froid`)

## Simulation du site (demo locale)

Ouvre 3 terminaux et lance:

```bash
# Terminal 1
cd backend
./venv/Scripts/python.exe manage.py runserver

# Terminal 2
cd frontend
npm run dev

# Terminal 3
cd simulator
python virtual_sensor.py --api-url http://127.0.0.1:8000/api/readings/ --interval 5
```

Puis ouvre `http://127.0.0.1:5173`.

## Partage Git

```bash
git add .
git commit -m "Build smart building multi-room simulation with interactive React UI"
git branch -M main
git remote add origin <TON_URL_GIT>
git push -u origin main
```
