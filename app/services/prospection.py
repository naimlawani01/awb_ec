"""Modèles d'emails de prospection Elite Cargo (fret aérien)."""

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
