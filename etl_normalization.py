import json
import os
import glob
from datetime import datetime

# Chemins d'accès (à adapter si besoin)
RAW_DATA_DIR = './data/bronze_raw/factures-json/*.json'
CLEAN_DATA_DIR = './data/silver_clean/'

def get_nested(d, keys, default=None):
    """Fonction utilitaire pour naviguer dans un JSON imbriqué en toute sécurité."""
    for key in keys:
        try:
            d = d[key]
        except (TypeError, KeyError):
            return default
    return d

def normalize_invoice(raw_json):
    """Transforme un JSON hétérogène en schéma pivot."""
    
    # Extraction de la variante (si disponible, sinon on déduit)
    schema_variant = raw_json.get("schema_variant", "inconnu")
    
    # Dictionnaire de mapping basé sur la roadmap
    normalized = {
        "invoice_id": get_nested(raw_json, ["glob", "fac_id"]) or raw_json.get("fac_id") or get_nested(raw_json, ["header", "invoiceNumber"]),
        "invoice_key": get_nested(raw_json, ["glob", "fac_key"]) or raw_json.get("fac_key"),
        "invoice_type": get_nested(raw_json, ["glob", "fac_type"]) or raw_json.get("fac_type", "INCONNU"),
        "source_platform": get_nested(raw_json, ["glob", "fac_emet"]) or raw_json.get("fac_emet") or get_nested(raw_json, ["flat_attrs", "plateforme_code"]),
        "issue_date": get_nested(raw_json, ["glob", "fac_sdate"]) or raw_json.get("fac_sdate") or get_nested(raw_json, ["header", "invoiceDate"]),
        "amount_ht": get_nested(raw_json, ["glob", "Montant_HT"]) or raw_json.get("montant_ht"),
        "amount_ttc": get_nested(raw_json, ["glob", "Montant_TTC"]) or raw_json.get("montant_ttc"),
        "currency": raw_json.get("fac_devise") or get_nested(raw_json, ["flat_attrs", "devise"], "EUR"),
        "issuer_name": get_nested(raw_json, ["tiers", "emetteur", "nom"]) or raw_json.get("emetteur_nom") or get_nested(raw_json, ["header", "issuerName"]),
        "issuer_siren": get_nested(raw_json, ["tiers", "emetteur", "siren"]) or raw_json.get("emetteur_siren"),
        "recipient_name": get_nested(raw_json, ["tiers", "recepteur", "nom"]) or raw_json.get("recepteur_nom"),
        "recipient_siren": get_nested(raw_json, ["tiers", "recepteur", "siren"]) or raw_json.get("recepteur_siren"),
        "pa_status": get_nested(raw_json, ["pa", "etat_actuel"], "INCONNU"),
        "workflow_status": get_nested(raw_json, ["workflow", "etat_actuel", "statut"], "INCONNU"),
        "schema_variant": schema_variant
        # Note : On pourrait ajouter la boucle pour traiter "lines" ici.
    }
    
    return normalized

def run_etl():
    if not os.path.exists(CLEAN_DATA_DIR):
        os.makedirs(CLEAN_DATA_DIR)

    files = glob.glob(RAW_DATA_DIR)
    print(f"{len(files)} fichiers trouvés dans la zone Bronze.")
    
    success_count = 0
    for file_path in files:
        with open(file_path, 'r', encoding='utf-8') as f:
            try:
                raw_data = json.load(f)
                clean_data = normalize_invoice(raw_data)
                
                # Sauvegarde dans la zone Silver
                filename = os.path.basename(file_path)
                clean_path = os.path.join(CLEAN_DATA_DIR, f"clean_{filename}")
                
                with open(clean_path, 'w', encoding='utf-8') as out_f:
                    json.dump(clean_data, out_f, indent=4)
                    
                success_count += 1
            except Exception as e:
                print(f"Erreur lors du traitement de {file_path}: {e}")
                
    print(f"ETL Terminé : {success_count}/{len(files)} factures normalisées avec succès.")

if __name__ == "__main__":
    run_etl()