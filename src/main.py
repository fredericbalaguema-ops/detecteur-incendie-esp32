from machine import Pin, ADC, PWM, I2C   # I2C pour l'écran
import dht                               # bibliothèque du capteur DHT
import time                              # pour les pauses
from lcd_i2c import LcdI2C               # notre pilote d'écran

RELAIS_ACTIF = 1                         # niveau qui active le relais

capteur = dht.DHT22(Pin(4))              # DHT22 sur GPIO 4

mq2 = ADC(Pin(34))                       # sortie analogique du MQ-2 sur GPIO 34
mq2.atten(ADC.ATTN_11DB)                 # lecture de 0 à 3,3 V

relais = Pin(26, Pin.OUT)                # commande du relais
relais.value(1 - RELAIS_ACTIF)           # relais au repos au démarrage

servo = PWM(Pin(18), freq=50)            # servo sur GPIO 18

def angle_servo(angle):
    impulsion = 500000 + (angle * 2000000) // 180   # angle (0-180°) converti en durée d'impulsion
    servo.duty_ns(impulsion)                        # envoie l'impulsion au servo

angle_servo(0)                           # trappe fermée au démarrage

i2c = I2C(0, scl=Pin(22), sda=Pin(21), freq=400000)   # bus I2C : SCL sur 22, SDA sur 21
adresses = i2c.scan()                                  # cherche les composants présents sur le bus
print("Adresses I2C trouvées :", [hex(a) for a in adresses])   # affiche leur adresse
lcd = LcdI2C(i2c, adresses[0])           # prend la première adresse trouvée (l'écran)

alerte = False                           # simulation : alerte désactivée au départ

while True:                              # boucle infinie
    capteur.measure()                    # mesure du DHT22
    temperature = capteur.temperature()  # température en °C
    humidite = capteur.humidity()        # humidité en %
    fumee = mq2.read()                   # valeur de 0 à 4095

    alerte = not alerte                  # inverse l'état à chaque tour (test uniquement)

    if alerte:
        relais.value(RELAIS_ACTIF)       # extracteur en marche
        angle_servo(90)                  # trappe ouverte
    else:
        relais.value(1 - RELAIS_ACTIF)   # extracteur arrêté
        angle_servo(0)                   # trappe fermée

    ligne1 = "T:{:.1f}C H:{:.0f}%".format(temperature, humidite)   # texte de la 1re ligne
    ligne2 = "F:{} {}".format(fumee, "ALERTE" if alerte else "OK")  # texte de la 2e ligne

    lcd.position(0, 0)                   # curseur au début de la ligne 1
    lcd.afficher("{:<16}".format(ligne1))  # écrit le texte, complété par des espaces jusqu'à 16
    lcd.position(0, 1)                   # curseur au début de la ligne 2
    lcd.afficher("{:<16}".format(ligne2))  # idem pour la ligne 2

    print("Temp :", temperature, "| Hum :", humidite, "| Fumée :", fumee, "| Alerte :", alerte)
    time.sleep(2)