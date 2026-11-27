from machine import Pin      # permet de piloter les broches de l'ESP32
import dht                   # bibliothèque du capteur DHT
import time                  # permet de faire des pauses

capteur = dht.DHT22(Pin(4))  # le DHT22 est branché sur la broche GPIO 4

while True:                  # boucle infinie : le programme tourne en continu
    capteur.measure()                    # demande une mesure au capteur
    temperature = capteur.temperature()  # lit la température en °C
    humidite = capteur.humidity()        # lit l'humidité en %
    print("Température :", temperature, "°C | Humidité :", humidite, "%")  # affiche dans la console
    time.sleep(2)            # attend 2 secondes (le DHT22 ne mesure pas plus vite)
