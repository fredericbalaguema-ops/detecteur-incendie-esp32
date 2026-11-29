# Détecteur d'incendie avec extraction (ESP32 + MicroPython)

Projet réalisé dans le cadre du cours d'électronique embarquée du laboratoire d'IA du CAEB, à Natitingou.

## Objectif

Détecter un début d'incendie en croisant deux capteurs (fumée et chaleur), puis déclencher une extraction de fumée (relais et moteur) et ouvrir une trappe (servomoteur). Le croisement des deux capteurs limite les fausses alertes.

## Fonctionnement

1. Au démarrage, le système laisse les capteurs se stabiliser, puis mesure l'air normal : c'est la référence (température et fumée). Si l'air est jugé trop chargé, il recommence.
2. À chaque mesure, il y a « chaleur » si la température dépasse la référence d'un écart, et « fumée » si le MQ-2 dépasse la sienne.
3. L'alerte se déclenche seulement si les deux conditions sont vraies plusieurs mesures de suite.
4. Une hystérésis évite que l'alerte clignote autour du seuil : une fois déclenchée, elle ne s'arrête que lorsque les mesures repassent un peu sous les seuils.
5. En alerte, le relais est activé (extracteur), la trappe s'ouvre, et l'écran LCD affiche l'état.

Tous les réglages (écarts, hystérésis, confirmations, angle du servo) se trouvent dans src/config.py.

## Matériel

- Carte ESP32
- Capteur de fumée MQ-2
- Capteur de température et d'humidité DHT22
- Module relais
- Petit moteur à courant continu avec hélice (extracteur)
- Servomoteur SG90 (trappe)
- Écran LCD I2C
- Buzzer (option, pas encore utilisé)

Le brochage complet est dans hardware/brochage.md.

## Organisation du dépôt

- src/main.py : programme principal
- src/config.py : réglages du détecteur
- src/lcd_i2c.py : pilote de l'écran LCD I2C
- tests/ : un script de test par composant
- simulation/ : fichier diagram.json de la simulation Wokwi
- hardware/ : brochage, schémas de câblage, photos des montages
- docs/ : documentation (fonctionnement de l'écran LCD I2C, fiche d'une page)

## Utilisation

Simulation sur wokwi.com : créer un projet MicroPython pour ESP32, copier le contenu de simulation/diagram.json dans l'onglet diagram.json, puis ajouter les trois fichiers de src/ (main.py, config.py, lcd_i2c.py).

Sur l'ESP32 (à valider au laboratoire) : copier main.py, config.py et lcd_i2c.py sur la carte avec Thonny.

## Règles de sécurité

- Aucune alimentation en 220 V : le moteur fonctionne en courant continu.
- Masse commune entre l'ESP32, le module relais et l'alimentation du moteur.
- Les entrées de l'ESP32 supportent 3,3 V au maximum : la sortie du MQ-2 passe par un pont diviseur de tension.
- Pour la démonstration, aucune flamme près des capteurs ni des fils.

## Avancement

- [x] Tableau de brochage
- [x] Simulation Wokwi
- [x] Logique d'alerte (fumée et chaleur) validée en simulation
- [ ] Tests des composants un par un sur le vrai matériel
- [ ] Mesure du vrai MQ-2 et réglage des seuils
- [ ] Livrables : schéma de câblage, code commenté, fiche d'une page, démonstration
- [ ] Bonus : envoi des mesures en Wi-Fi vers une page web

## Limites connues

- Les seuils de la simulation ne sont pas valables pour le vrai MQ-2 : ils doivent être réglés avec des mesures réelles.
- La référence n'est mesurée qu'au démarrage : une dérive lente du capteur n'est pas compensée.
- Le MQ-2 réagit à d'autres gaz que la fumée, et le DHT22 ne fait qu'une mesure toutes les 2 secondes.
- Projet pédagogique : il ne remplace pas un détecteur d'incendie certifié.

## Auteurs

- BALAGUEMA A. Frédéric
- GBENOU Arielle
