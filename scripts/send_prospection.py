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
from app.services.prospection import SIGNATURE, pick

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
