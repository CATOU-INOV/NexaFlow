# NexaFlow Analytics

Plateforme de facturation dématérialisée avec pipeline de conformité documentaire.

## Architecture

```
Sources (JSON / PDF)
        ↓
  [MinIO - Data Lake]        bronze → silver → gold
        ↓
  [ETL A Priori]             etl_normalization.py
        ↓
  [MongoDB - OLTP]           20 000 factures indexées
        ↓
  [FastAPI - Backend]        OCR, conformité, webhooks
        ↓
  [n8n - Orchestration]      CONFORME → Gold / CRITIQUE → Review
        ↓
  [Next.js - Frontend]       Upload, conformité, catalogue
```

## Prérequis

- Docker + Docker Compose
- Python 3.11+

```bash
pip install pymongo
```

## Démarrage

### 1. Lancer l'infrastructure

```bash
docker compose up -d
```

Attendre ~15 secondes. Services disponibles :

| Service | URL | Credentials |
|---|---|---|
| Frontend Next.js | http://localhost:3000 | — |
| Backend FastAPI | http://localhost:8000/docs | — |
| n8n | http://localhost:5678 | admin / admin |
| MinIO | http://localhost:9001 | minioadmin / minioadmin |
| MongoDB | localhost:27018 | — |

### 2. Charger les données (20 000 factures)

```bash
# Normalisation bronze → silver
python3.11 etl_normalization.py

# Chargement MongoDB
python3.11 load_oltp_mongo.py

# Création des index
python3.11 optimize_mongo.py
```

### 3. Configurer n8n

1. Ouvrir http://localhost:5678
2. **Settings → Import workflow** → importer `n8n-workflow.json`
3. Activer le workflow (toggle en haut à droite)

## Utilisation

### Upload d'une facture

1. Aller sur http://localhost:3000
2. Déposer un fichier JSON ou PDF dans l'interface
3. Le document apparaît dans la file de conformité

### Test de détection d'anomalies

Déposer simultanément un bon de commande et une facture avec des quantités différentes — le moteur de règles déclenche une alerte critique et bloque la validation automatique.

### Catalogue de factures

Onglet **Espace Métier** → filtres par statut, plateforme, recherche texte, pagination.

## Benchmarks OLTP (MongoDB, 20 000 factures)

```bash
python3.11 benchmark.py
```

Résultats attendus :
- Recherche par `invoice_id` : ~4 ms
- Mise à jour de statut : ~13 ms
- Vérification doublon (SIREN + ID) : ~39 ms

## Arrêt

```bash
docker compose down

# Tout effacer (volumes inclus)
docker compose down -v
```

## Stack

- **MinIO** — Data Lake S3-compatible, zones bronze/silver/gold
- **MongoDB 7** — OLTP, indexes composites
- **FastAPI / Python 3.11** — API REST, OCR (EasyOCR), détection d'anomalies
- **n8n** — Orchestration par webhook, routing par niveau de risque
- **Next.js 16 / React 19 / TypeScript** — Interface métier
- **Docker Compose** — Infrastructure conteneurisée
