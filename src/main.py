from machine import Pin, ADC, PWM, I2C   # matériel de l'ESP32
import dht                               # bibliothèque du capteur DHT
import time                              # pour les pauses
from lcd_i2c import LcdI2C               # notre pilote d'écran
import config                            # nos réglages (fichier config.py)

# ---------- Branchements ----------
capteur = dht.DHT22(Pin(4))              # DHT22 sur GPIO 4

mq2 = ADC(Pin(34))                       # MQ-2 (sortie analogique) sur GPIO 34
mq2.atten(ADC.ATTN_11DB)                 # lecture de 0 à 3,3 V

relais = Pin(26, Pin.OUT)                # relais (extracteur) sur GPIO 26

servo = PWM(Pin(18), freq=50)            # servo (trappe) sur GPIO 18

i2c = I2C(0, scl=Pin(22), sda=Pin(21), freq=400000)   # bus I2C de l'écran
lcd = LcdI2C(i2c, i2c.scan()[0])         # écran à la première adresse trouvée

# ---------- Fonctions ----------
def angle_servo(angle):
    impulsion = 500000 + (angle * 2000000) // 180   # angle (0-180°) converti en durée d'impulsion
    servo.duty_ns(impulsion)                        # envoie l'impulsion au servo

def lire_fumee():
    total = 0                            # somme des lectures
    for i in range(10):                  # 10 lectures rapides
        total += mq2.read()              # ajoute la lecture du MQ-2
        time.sleep_ms(5)                 # petite pause entre deux lectures
    return total // 10                   # renvoie la moyenne : valeur plus stable

def commander(alerte):
    if alerte:
        relais.value(config.RELAIS_ACTIF)        # extracteur en marche
        angle_servo(config.ANGLE_OUVERT)         # trappe ouverte
    else:
        relais.value(1 - config.RELAIS_ACTIF)    # extracteur arrêté
        angle_servo(config.ANGLE_FERME)          # trappe fermée

def afficher(ligne1, ligne2):
    lcd.position(0, 0)                   # début de la ligne 1
    lcd.afficher("{:<16}".format(ligne1))   # texte complété par des espaces jusqu'à 16
    lcd.position(0, 1)                   # début de la ligne 2
    lcd.afficher("{:<16}".format(ligne2))

# ---------- Démarrage : état de repos ----------
commander(False)                         # extracteur arrêté, trappe fermée

afficher("Preparation", "des capteurs")
time.sleep(config.PRECHAUFFAGE_S)        # laisse le temps aux capteurs de se stabiliser

# ---------- Mesure de la référence (air normal) ----------
afficher("Calibration", "air normal")
somme_temp = 0                           # somme des températures mesurées
somme_fumee = 0                          # somme des valeurs de fumée
nb = 0                                   # nombre de mesures réussies
while nb < config.NB_MESURES_REF:
    try:
        capteur.measure()                        # mesure du DHT22
        somme_temp += capteur.temperature()      # ajoute la température
        somme_fumee += lire_fumee()              # ajoute la fumée
        nb += 1                                  # une mesure de plus
    except OSError:
        print("Erreur de lecture du DHT22, nouvel essai")   # le DHT22 rate parfois une mesure
    time.sleep(config.PAUSE_S)

ref_temp = somme_temp / nb               # température de référence (moyenne)
ref_fumee = somme_fumee / nb             # fumée de référence (moyenne)
print("Référence : temp =", ref_temp, "| fumée =", ref_fumee)

# ---------- Boucle principale ----------
confirmations = 0                        # nombre de tours de suite avec chaleur ET fumée
alerte = False                           # état de l'alerte

while True:
    try:
        capteur.measure()                        # mesure du DHT22
        temperature = capteur.temperature()      # température en °C
    except OSError:
        print("Erreur de lecture du DHT22")      # on saute ce tour
        time.sleep(config.PAUSE_S)
        continue

    fumee = lire_fumee()                 # fumée (moyenne de 10 lectures)

    # Seuils : plus bas quand l'alerte est déjà active (hystérésis)
    if alerte:
        seuil_temp = ref_temp + config.ECART_TEMP - config.HYST_TEMP
        seuil_fumee = ref_fumee + config.ECART_FUMEE - config.HYST_FUMEE
    else:
        seuil_temp = ref_temp + config.ECART_TEMP
        seuil_fumee = ref_fumee + config.ECART_FUMEE

    chaud = temperature >= seuil_temp    # True s'il fait trop chaud
    enfume = fumee >= seuil_fumee        # True s'il y a de la fumée

    if chaud and enfume:                 # les DEUX conditions sont vraies
        confirmations += 1               # un tour de confirmation de plus
    else:
        confirmations = 0                # sinon on repart de zéro

    alerte = confirmations >= config.CONFIRMATIONS   # alerte si assez de tours de suite
    commander(alerte)                    # applique l'état au relais et au servo

    # Texte de l'écran
    if alerte:
        etat = "ALERTE"
    elif chaud and enfume:
        etat = "VERIFICATION"
    elif chaud:
        etat = "CHALEUR"
    elif enfume:
        etat = "FUMEE"
    else:
        etat = "OK"
    afficher("T:{:.1f} F:{}".format(temperature, fumee), etat)

    print("T =", temperature, "(seuil", seuil_temp, ") | F =", fumee, "(seuil", seuil_fumee, ") | alerte =", alerte)
    time.sleep(config.PAUSE_S)
