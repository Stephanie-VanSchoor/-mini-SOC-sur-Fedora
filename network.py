
import subprocess
import json

def diagnostic_reseau():

    infos = {}

    # Interfaces et adresses IP
    resultat = subprocess.run(
        ["ip", "-j", "addr"],
        capture_output=True,
        text=True,
        check=True
    )

    interfaces = json.loads(resultat.stdout)

    infos["interfaces"] = []

    for interface in interfaces:
        adresses = []

        for adresse in interface.get("addr_info", []):
            adresses.append({
                "famille": adresse.get("family"),
                "adresse": adresse.get("local"),
                "prefixe": adresse.get("prefixlen")
            })

        infos["interfaces"].append({
            "nom": interface["ifname"],
            "etat": interface.get("operstate"),
            "adresses": adresses
        })

    # Route par défaut
    resultat = subprocess.run(
        ["ip", "-j", "route", "show", "default"],
        capture_output=True,
        text=True,
        check=True
    )

    infos["passerelles"] = json.loads(resultat.stdout)

    return infos


if __name__ == "__main__":
    print(json.dumps(diagnostic_reseau(), indent=4))
