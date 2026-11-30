
import json
from datetime import datetime
from pathlib import Path

def enregistrer_rapport(donnees):

    dossier = Path("logs")
    dossier.mkdir(exist_ok=True)

    date = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    fichier = dossier / f"rapport_{date}.json"

    with fichier.open("w", encoding="utf-8") as sortie:
        json.dump(donnees, sortie, indent=4, ensure_ascii=False)

    return fichier


if __name__ == "__main__":
    exemple = {
        "test": "Fedora Monitor fonctionne"
    }

    chemin = enregistrer_rapport(exemple)
    print(f"Rapport enregistré : {chemin}")
