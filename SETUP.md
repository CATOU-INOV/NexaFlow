# Setup — NexaFlow Analytics

## Prérequis
- Docker + Docker Compose installés
- Python 3.11+ avec pip
- Dépendances Python root : `pip install pymongo clickhouse-connect`

---

## 1. Démarrer l'infrastructure

```bash
docker compose up -d
```

Attend ~15 secondes que tous les services soient prêts.

Services lancés :
- MinIO (Data Lake)      → http://localhost:9001  (minioadmin / minioadmin)
- MongoDB (OLTP)         → localhost:27018  (port 27017 réservé au MongoDB Homebrew local)
- Backend FastAPI        → http://localhost:8000
- Frontend Next.js       → http://localhost:3000
- n8n (orchestration)    → http://localhost:5678

---

## 2. Charger les données

Depuis la racine du projet :

```bash
# Étape 1 — Normaliser les 20 000 factures (bronze → silver)
python etl_normalization.py

# Étape 2 — Charger MongoDB Docker (OLTP)
# Note : port 27018 = MongoDB Docker (27017 est pris par MongoDB Homebrew local)
python3.11 load_oltp_mongo.py

# Étape 3 — Créer les index MongoDB
python3.11 optimize_mongo.py
```

---

## 3. Vérifier que tout tourne

```bash
# Voir les conteneurs actifs
docker compose ps

# Tester le backend
curl http://localhost:8000/docs

# Tester MongoDB (compte les factures)
docker exec nexaflow-mongo mongosh --eval "db.getSiblingDB('nexaflow').invoices.countDocuments({})"

# Tester l'endpoint factures
curl "http://localhost:8000/invoices?limit=3"
```

---

## 4. Lancer les benchmarks (démo)

```bash
# Benchmark OLTP (MongoDB)
python3.11 benchmark.py
```

---

## 5. Arrêter

```bash
docker compose down
```

Pour tout effacer (volumes inclus) :
```bash
docker compose down -v
```
