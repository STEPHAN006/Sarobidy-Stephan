# Rapport : Mini Messagerie Sécurisée

**Auteur :** AROVANA Rakotorahalahy Stephan
             Razafindralambo Aina Sarobidy 
**Niveau :** L2 Informatique  

## 1. Introduction
Ce projet implémente une messagerie sécurisée minimale en Python, garantissant la confidentialité, l'intégrité et l'authenticité des messages échangés.

## 2. Choix Techniques et Sécurité

### 2.1 Chiffrement Hybride
Nous utilisons une approche hybride car RSA est trop lent et limité en taille pour chiffrer directement les messages. 
- **AES-256-GCM** chiffre les données volumineuses pour sa rapidité et sa sécurité.
- **RSA-2048** chiffre uniquement la clé AES de session.

### 2.2 Confidentialité vs Authenticité
L'utilisation de **AES-GCM** fournit une authentification "interne" via un tag. Cependant, cela ne garantit pas que le message provient bien du bon expéditeur (identité). C'est pourquoi nous ajoutons une **Signature RSA-PSS** sur le paquet chiffré.

### 2.3 Documentation des Tests d'Attaque
Nous avons validé la sécurité du système via deux scénarios d'attaque automatisés dans `test_pipeline.py` :

*   **Attaque 1 — Corruption du message (Intégrité)** :
    *   **Action** : Modification arbitraire d'un caractère dans le champ `ciphertext` du JSON.
    *   **Résultat** : La signature devient invalide car elle a été calculée sur le contenu original. Le système détecte la fraude dès l'étape de vérification de signature et rejette le message avec l'erreur `Signature invalide`.
*   **Attaque 2 — Falsification de signature (Authenticité)** :
    *   **Action** : Modification de la valeur du champ `signature`.
    *   **Résultat** : La vérification RSA-PSS échoue. Le message est rejeté avant toute tentative de déchiffrement, empêchant ainsi des attaques potentielles sur l'algorithme de déchiffrement lui-même.

### 2.4 Améliorations possibles
*   **Anti-Replay** : Bien que AES-GCM utilise un nonce unique, cela n'empêche pas un attaquant de renvoyer exactement le même paquet JSON valide. L'ajout d'un `timestamp` signé permettrait de vérifier la fraîcheur du message.

## 3. Questions de réflexion

1.  **Pourquoi AES-GCM plutôt qu'AES-CBC ?**
    Le mode GCM est plus complet car il gère le chiffrement et l'intégrité avec le tag directement. Avec le CBC on aurait dû rajouter un HMAC à part pour être sûr que le message n'a pas été modifié. GCM est aussi plus rapide car il peut traiter les blocs de données en même temps sur les nouveaux processeurs.

2.  **Réutilisation du nonce avec la même clé AES ?**
    C'est une grave erreur car le GCM fonctionne un peu comme un chiffrement par flux. Si on utilise le même nonce et la même clé pour deux messages différents un attaquant peut faire un XOR entre les deux et retrouver ce qui est écrit très facilement sans avoir la clé.

3.  **OAEP vs PKCS#1 v1.5 ?**
    Le format v1.5 est vieux et vulnérable à des attaques de type Padding Oracle. Un pirate peut deviner le contenu en analysant les erreurs envoyées par le serveur. L'OAEP rajoute du hasard et des hachages qui rendent ces attaques impossibles donc c'est beaucoup mieux.

4.  **Implémentation du Perfect Forward Secrecy (PFS) ?**
    On utiliserait un échange de clés Diffie-Hellman éphémère. Dans ce cas RSA ne servirait plus à chiffrer la clé directement mais juste à signer l'échange pour prouver l'identité. Comme ça si quelqu'un vole la clé privée RSA plus tard il ne pourra toujours pas lire les anciens messages.

5.  **AES-GCM seul suffit-il à garantir l'authenticité ?**
    Il garantit que le message n'a pas été modifié mais pas l'identité de celui qui l'a envoyé. Comme la clé publique est accessible à tout le monde n'importe qui pourrait nous envoyer un message chiffré donc on a absolument besoin de la signature RSA-PSS pour être sûr de l'expéditeur.

## 4. Conclusion
Le système respecte les standards cryptographiques actuels (NIST) et applique la règle d'or de la cryptographie : "Verify then Decrypt".
