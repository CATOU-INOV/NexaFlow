import os
from pymongo import MongoClient, ASCENDING

def create_indexes():
    print("Connexion à MongoDB...")
    client = MongoClient(os.getenv("MONGO_URI", "mongodb://localhost:27018/"))
    collection = client["nexaflow"]["invoices"]

    print("⏳ Création des index en cours...")

    # 1. Index simple sur l'ID de facture (on le met "unique" pour empêcher physiquement les doublons)
    collection.create_index("invoice_id", unique=True)
    
    # 2. Index simples demandés par ta roadmap pour accélérer les recherches fréquentes
    collection.create_index("issuer_siren")
    collection.create_index("recipient_siren")
    collection.create_index("pa_status")
    collection.create_index("workflow_status")

    # 3. Index composé (Compound Index)
    # Spécifiquement pour accélérer notre "Test 3" qui cherche le couple (SIREN + ID)
    collection.create_index([("issuer_siren", ASCENDING), ("invoice_id", ASCENDING)])

    print("✅ Tous les index ont été créés avec succès !")

    # Afficher la liste des index pour vérifier
    print("\nListe des index actuels sur la collection 'invoices' :")
    for index in collection.list_indexes():
        print(f" - {index['name']}")

if __name__ == "__main__":
    create_indexes()