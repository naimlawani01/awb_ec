"""Envoi des emails de prospection Elite Cargo (fret aérien).

Usage (depuis la racine du projet, avec le .env déjà configuré) :
    python -m scripts.send_prospection prospects_elite_cargo.csv --test   # affiche, n'envoie rien
    python -m scripts.send_prospection prospects_elite_cargo.csv          # envoie

Le CSV doit avoir les colonnes : nom, secteur, email. Seules les lignes avec un
email et sans statut "envoyé" sont traitées ; la colonne `statut_envoi` est mise à jour.
Secteurs : agro, peche, minier (ou, mines, mine).
"""
import csv
import sys
import time
from datetime import date

from app.services.email_service import send_plain_email

SIGNATURE = (
    "\n\nCordialement,\nElite Cargo, Conakry\n"
    "+224 622 65 25 11 | info@elite-cargo.net | elite-cargo.net"
)

TEMPLATES = {
    "agro": (
        "Export aérien de vos produits frais depuis Conakry",
        "Bonjour,\n\nElite Cargo est un transitaire installé à Conakry depuis 1997, spécialisé "
        "dans le fret aérien et le dédouanement.\n\nNous accompagnons des exportateurs de produits "
        "frais (fruits, légumes) sur leurs envois par avion : réservation du fret, documents "
        "d'export, formalités douanières, suivi jusqu'à l'arrivée.\n\nSi vous expédiez ou comptez "
        "expédier vos produits, je serais heureux de vous envoyer une offre de tarifs adaptée à "
        "vos volumes et destinations.\n\nSeriez-vous disponible pour un court échange cette semaine ?",
    ),
    "peche": (
        "Fret aérien pour vos produits de la mer au départ de Conakry",
        "Bonjour,\n\nElite Cargo est un transitaire basé à Conakry depuis 1997, spécialisé dans le "
        "fret aérien et le dédouanement.\n\nNous gérons l'export aérien de produits de la mer : "
        "réservation de fret, documents sanitaires et douaniers, suivi des expéditions.\n\n"
        "Je peux vous préparer une proposition tarifaire selon vos produits, volumes et "
        "destinations habituelles.\n\nPuis-je vous appeler ou vous envoyer une offre ?",
    ),
    "minier": (
        "Fret aérien et dédouanement pour vos opérations en Guinée",
        "Bonjour,\n\nElite Cargo est un transitaire installé à Conakry depuis 1997, spécialisé dans "
        "le fret aérien, le transit et le dédouanement.\n\nNous pouvons vous accompagner sur "
        "l'import urgent de pièces et d'équipements, l'export d'échantillons ou de produits de "
        "valeur, avec un interlocuteur unique à Conakry.\n\nAuriez-vous un contact au service "
        "logistique ou achats avec qui je pourrais échanger ?",
    ),
}
ALIAS = {"or": "minier", "mines": "minier", "mine": "minier", "pêche": "peche"}


def pick(secteur: str):
    s = (secteur or "").strip().lower()
    return TEMPLATES.get(ALIAS.get(s, s)) or TEMPLATES["agro"]


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    test = "--test" in sys.argv
    if not args:
        sys.exit(__doc__)
    path = args[0]
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        fields = list(reader.fieldnames)
        rows = list(reader)
    for c in ("statut_envoi", "date_envoi"):
        if c not in fields:
            fields.append(c)

    sent = 0
    for r in rows:
        email = (r.get("email") or "").strip()
        if not email or (r.get("statut_envoi") or "") == "envoyé":
            continue
        subject, body = pick(r.get("secteur"))
        body += SIGNATURE
        if test:
            print(f"[TEST] À : {email}\nObjet : {subject}\n{body}\n{'-' * 40}")
            continue
        try:
            send_plain_email(subject, body, email, reply_to="info@elite-cargo.net")
            r["statut_envoi"], r["date_envoi"] = "envoyé", date.today().isoformat()
            sent += 1
            print(f"OK  {r.get('nom')} <{email}>")
            time.sleep(5)
        except Exception as e:  # noqa: BLE001
            print(f"ERREUR {email} : {e}")

    if test:
        print("Mode test : rien envoyé, CSV inchangé.")
        return
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)
    print(f"{sent} email(s) envoyé(s).")


if __name__ == "__main__":
    main()
