
import os
import platform
import shutil
import subprocess

def diagnostic_systeme():
    infos = {}

    # Identité du système
    infos["machine"] = platform.node()
    infos["noyau"] = platform.release()
    infos["architecture"] = platform.machine()

    # Temps de fonctionnement
    with open("/proc/uptime", "r") as fichier:
        secondes = float(fichier.read().split()[0])
        infos["uptime_heures"] = round(secondes / 3600, 2)

    # Mémoire
    with open("/proc/meminfo", "r") as fichier:
        memoire = {}
        for ligne in fichier:
            cle, valeur = ligne.split(":", 1)
            memoire[cle] = int(valeur.strip().split()[0])

    total = memoire["MemTotal"]
    disponible = memoire["MemAvailable"]

    infos["ram_total_gib"] = round(total / 1048576, 2)
    infos["ram_disponible_gib"] = round(disponible / 1048576, 2)
    infos["ram_utilisee_pct"] = round(
        (1 - disponible / total) * 100, 1
    )

    # Disque racine
    disque = shutil.disk_usage("/")
    infos["disque_total_gib"] = round(disque.total / 1073741824, 2)
    infos["disque_libre_gib"] = round(disque.free / 1073741824, 2)

    return infos


if __name__ == "__main__":
    for nom, valeur in diagnostic_systeme().items():
        print(f"{nom}: {valeur}")
