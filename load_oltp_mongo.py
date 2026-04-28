import os
import glob
import json
from pymongo import MongoClient

# Chemins et paramètres de connexion
CLEAN_DATA_DIR = './data/silver_clean/*.json'
MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27018/")
DB_NAME = "nexaflow"
COLLECTION_NAME = "invoices"

def load_to_mongo():
    print("Tentative de connexion à MongoDB...")
    try:
        # Timeout court pour vite détecter si MongoDB n'est pas allumé
        client = MongoClient(MONGO_URI, serverSelectionTimeoutMS=5000)
        client.admin.command('ping') 
        print("✅ Connexion à MongoDB réussie !")
        
        db = client[DB_NAME]
        collection = db[COLLECTION_NAME]
    except Exception as e:
        print(f"❌ Erreur de connexion : Vérifie que MongoDB est bien lancé.\nDétails : {e}")
        return

    files = glob.glob(CLEAN_DATA_DIR)
    if not files:
        print("Aucun fichier trouvé dans la zone Silver.")
        return
        
    print(f"📦 {len(files)} fichiers trouvés. Chargement en mémoire...")

    documents = []
    for file_path in files:
        with open(file_path, 'r', encoding='utf-8') as f:
            documents.append(json.load(f))

    print("🚀 Insertion des documents dans MongoDB en cours (cela peut prendre quelques secondes)...")
    
    # On vide la collection avant d'insérer pour éviter les doublons si tu relances le script
    collection.delete_many({}) 
    
    # insert_many est beaucoup plus rapide que d'insérer facture par facture
    collection.insert_many(documents)
    
    print(f"🎉 Succès ! {len(documents)} factures insérées dans la base '{DB_NAME}', collection '{COLLECTION_NAME}'.")

if __name__ == "__main__":
    load_to_mongo()