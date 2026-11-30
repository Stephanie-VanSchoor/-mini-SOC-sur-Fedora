
import json

from system import diagnostic_systeme
from network import diagnostic_reseau
from services import verifier_services
from reports import enregistrer_rapport


def main():

    print("===== FEDORA MONITOR =====")

    rapport = {
        "systeme": diagnostic_systeme(),
        "reseau": diagnostic_reseau(),
        "services": verifier_services()
    }

    print(json.dumps(rapport, indent=4, ensure_ascii=False))

    fichier = enregistrer_rapport(rapport)

    print("\n===== DIAGNOSTIC TERMINE =====")
    print(f"Rapport sauvegarde : {fichier}")


if __name__ == "__main__":
    main()
