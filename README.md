# Fedora Monitor

**Outil de diagnostic et de supervision système pour Fedora Linux, développé en Python.**

## Présentation

Fedora Monitor est un outil d'administration Linux permettant de centraliser les informations essentielles d'une machine Fedora.

Il collecte les données système et réseau, surveille plusieurs services systemd et génère des rapports au format JSON.

## Fonctionnalités

- **Diagnostic système** : nom de machine, noyau, architecture, uptime, mémoire RAM et espace disque.
- **Diagnostic réseau** : interfaces réseau, adresses IPv4/IPv6 et passerelle par défaut.
- **Surveillance des services** : vérification de l'état de NetworkManager, firewalld et sshd.
- **Rapports JSON** : sauvegarde horodatée des diagnostics dans un répertoire `logs/`.

## Technologies utilisées

- Python 3
- Linux / Fedora
- systemd
- iproute2
- JSON

## Structure du projet

text
fedora-monitor/
├── main.py
├── system.py
├── network.py
├── services.py
├── reports.py
└── logs/


## Installation et utilisation

Cloner le dépôt :

bash
git clone URL_DU_DEPOT
cd fedora-monitor


Lancer le diagnostic :

bash
python3 main.py


Un rapport JSON est automatiquement généré dans le dossier `logs/`.

## Objectifs pédagogiques

Ce projet permet de mettre en pratique :

- La programmation Python pour l'administration Linux.
- L'utilisation de subprocess pour interroger les commandes système.
- L'exploitation de données JSON.
- L'interaction avec systemd.
- La collecte et la centralisation des informations système et réseau.

## État du projet
Version 0.1 — Première version fonctionnelle.

Projet personnel en cours de développement.
Auteur Vanschoor Stephanie
**Version 0.1 — Première version fonctionnelle.**

Projet personnel en cours de développement.
