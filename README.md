# Détecteur d'incendie avec extraction (ESP32 + MicroPython)

Projet réalisé dans le cadre du cours d'électronique embarquée du laboratoire d'IA du CAEB, à Natitingou.

## Objectif

Détecter un début d'incendie à l'aide de deux capteurs, puis déclencher une extraction de fumée et ouvrir une trappe. Le système croise la température et la fumée pour limiter les fausses alertes.

## Matériel

- Carte ESP32
- Capteur de fumée MQ-2
- Capteur de température et d'humidité DHT22
- Module relais
- Petit moteur à courant continu avec hélice (extracteur)
- Servomoteur SG90 (trappe)
- Écran LCD I2C
- Buzzer (option)

## Organisation du dépôt

- src/ : code MicroPython du projet
- tests/ : un script de test par composant
- simulation/ : fichiers de simulation Wokwi
- hardware/ : brochage, schémas de câblage, photos des montages
- docs/ : fiche d'une page, notes de travail

## Règles de sécurité

- Aucune alimentation en 220 V : le moteur fonctionne en courant continu.
- Masse commune entre l'ESP32, le module relais et l'alimentation du moteur.
- Les entrées de l'ESP32 supportent 3,3 V au maximum.

## Avancement

- [ ] Cahier des charges et tableau de brochage
- [ ] Simulation Wokwi
- [ ] Tests des composants un par un
- [ ] Logique d'alerte (fumée et chaleur)
- [ ] Livrables : schéma, code commenté, fiche d'une page, démonstration
- [ ] Bonus : envoi des mesures en Wi-Fi vers une page web

## Auteurs
-BALAGUEMA A. Frédéric
-GBENOU Arielle