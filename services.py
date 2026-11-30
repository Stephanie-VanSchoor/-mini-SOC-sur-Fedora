
import subprocess

def verifier_services():

    services = [
        "NetworkManager",
        "firewalld",
        "sshd"
    ]

    resultats = {}

    for service in services:
        resultat = subprocess.run(
            ["systemctl", "is-active", service],
            capture_output=True,
            text=True
        )

        etat = resultat.stdout.strip()

        resultats[service] = etat or "inconnu"

    return resultats


if __name__ == "__main__":
    for service, etat in verifier_services().items():
        print(f"{service}: {etat}")
