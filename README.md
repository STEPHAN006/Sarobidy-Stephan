# Mini Messagerie Sécurisée (secure_msg)

Projet de TP pour L2 Informatique — Sécurité & Cryptographie.
## Groupe : Team Stephan
### AROVANA Rakotorahalahy Stephan
### RAZAFINDRALAMBO Aina Sarobidy 

## Installation

Assurez-vous d'avoir Python 3.10+ installé.
Installez la bibliothèque `cryptography` :

```bash
pip install cryptography
```

## Structure du Projet

- `keygen.py` : Génération des clés RSA-2048.
- `load_keys.py` : Utilitaire de chargement des clés PEM.
- `encrypt.py` : Chiffrement hybride (AES-256-GCM + RSA-OAEP).
- `sign.py` : Signature numérique RSA-PSS.
- `verify.py` : Vérification de signature.
- `decrypt.py` : Déchiffrement complet avec vérification préalable.
- `main.py` : Interface en ligne de commande.

## Utilisation

### 1. Générer les clés
```bash
python main.py --action keygen
```

### 2. Envoyer un message sécurisé
```bash
python main.py --action send --msg "Mon message secret" > msg.json
```

### 3. Recevoir/Déchiffrer un message
```bash
python main.py --action receive --packet msg.json
```

## Tests Automatisés

Un script de test est fourni pour valider le pipeline complet et les scénarios d'attaque (corruption et falsification) :

```bash
python test_pipeline.py
```

## Justifications Techniques

- **AES-256-GCM** : Offre à la fois confidentialité et intégrité (AEAD). Le nonce de 96 bits garantit l'unicité du chiffrement pour une même clé.
- **RSA-2048 (OAEP)** : Utilisé pour sécuriser l'échange de la clé AES. OAEP est préféré au padding PKCS#1 v1.5 car il est mathématiquement prouvé sûr contre les attaques à texte clair choisi.
- **RSA-PSS** : Standard moderne pour les signatures, offrant une meilleure sécurité que le padding PKCS#1 v1.5.
- **Ordre Critique** : Le système vérifie la signature **AVANT** de tenter tout déchiffrement pour éviter les attaques de type oracle de déchiffrement.
