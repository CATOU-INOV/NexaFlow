import time
from pymongo import MongoClient

# Connexion à MongoDB
MONGO_URI = "mongodb://localhost:27017/"
client = MongoClient(MONGO_URI)
db = client["nexaflow"]
collection = db["invoices"]

def measure_time(func, *args):
    """Fonction utilitaire pour chronométrer une requête."""
    start_time = time.time()
    result = func(*args)
    end_time = time.time()
    duration_ms = (end_time - start_time) * 1000
    return result, duration_ms

def run_oltp_benchmark():
    print("--- DÉBUT DU BENCHMARK OLTP (MongoDB) ---")
    
    # 1. On récupère une facture au hasard pour faire nos tests
    sample_invoice = collection.find_one()
    if not sample_invoice:
        print("Erreur: La base est vide.")
        return
        
    test_id = sample_invoice["invoice_id"]
    test_siren = sample_invoice["issuer_siren"]
    
    print(f"Facture de test sélectionnée : {test_id}\n")

    # --- Test 1 : Recherche unitaire (Lecture par ID) ---
    # Scénario : Afficher le détail complet d'une facture
    _, duration = measure_time(collection.find_one, {"invoice_id": test_id})
    print(f"1. Recherche par invoice_id : {duration:.2f} ms")

    # --- Test 2 : Mise à jour de statut ---
    # Scénario : Passer le statut à "ACCEPTEE"
    update_query = {"invoice_id": test_id}
    new_values = {"$set": {"pa_status": "ACCEPTEE"}}
    _, duration = measure_time(collection.update_one, update_query, new_values)
    print(f"2. Mise à jour du statut (Update) : {duration:.2f} ms")

    # --- Test 3 : Vérification de doublon ---
    # Scénario : Bloquer l'insertion si le couple SIREN + Num_Facture existe déjà
    duplicate_query = {"issuer_siren": test_siren, "invoice_id": test_id}
    _, duration = measure_time(collection.count_documents, duplicate_query)
    print(f"3. Vérification de doublon (SIREN + ID) : {duration:.2f} ms")

    print("\n--- FIN DU BENCHMARK ---")
    print("Astuce : Pour accélérer ces temps, il faudra créer des index ! (Prochaine étape)")

if __name__ == "__main__":
    run_oltp_benchmark()