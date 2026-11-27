# Brochage ESP32

| Composant | Broche du composant | Broche ESP32 | Alimentation | Remarque |
|---|---|---|---|---|
| DHT22 | DATA | GPIO 4 | 3,3 V | |
| MQ-2 | AO (sortie analogique) | GPIO 34 (ADC1) | 5 V | Passer par un pont diviseur de tension |
| Module relais | IN | GPIO 26 | 5 V | Vérifier s'il s'active à 0 ou à 1 |
| Servomoteur SG90 | Signal | GPIO 18 | 5 V | Signal PWM |
| LCD I2C | SDA | GPIO 21 | 5 V | |
| LCD I2C | SCL | GPIO 22 | 5 V | Vérifier l'adresse I2C (souvent 0x27) |
| Buzzer (option) | + | GPIO 27 | | |

## Moteur (extracteur)

5 V -> COM du relais ; NO du relais -> fil rouge du moteur ; fil noir -> GND.
Diode de roue libre en parallèle du moteur (bande du côté du fil rouge).

## Masse

Toutes les masses (GND) sont reliées entre elles : ESP32, relais, servo, LCD, capteurs, alimentation du moteur.

## Pont diviseur du MQ-2

AO -> R1 -> point milieu -> R2 -> GND ; le point milieu va sur GPIO 34.
Avec R1 = 10 kΩ et R2 = 20 kΩ, la tension maximale envoyée à l'ESP32 est d'environ 3,3 V.