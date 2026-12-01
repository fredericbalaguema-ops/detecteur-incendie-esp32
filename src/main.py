
from machine import Pin, ADC, PWM, I2C
import dht
import time
from lcd_i2c import LcdI2C
import config
debut = time.ticks_ms() 

# ---------- Branchements ----------
capteur = dht.DHT22(Pin(4))

mq2 = ADC(Pin(34))
mq2.atten(ADC.ATTN_11DB)

relais = Pin(26, Pin.OUT)

servo = PWM(Pin(18), freq=50)

buzzer = Pin(27, Pin.OUT)
buzzer.value(0)  # Buzzer désactivé au démarrage

i2c = I2C(0, scl=Pin(22), sda=Pin(21), freq=400000)
lcd = LcdI2C(i2c, i2c.scan()[0])


# ---------- Fonctions ----------
def angle_servo(angle):
    impulsion = 500000 + (angle * 2000000) // 180
    servo.duty_ns(impulsion)


def lire_fumee():
    total = 0

    for i in range(10):
        total += mq2.read()
        time.sleep_ms(5)

    return total // 10


def commander(alerte):
    if alerte:
        relais.value(config.RELAIS_ACTIF)
        angle_servo(config.ANGLE_OUVERT)
        buzzer.value(1)
    else:
        relais.value(1 - config.RELAIS_ACTIF)
        angle_servo(config.ANGLE_FERME)
        buzzer.value(0)


def afficher(ligne1, ligne2):
    lcd.position(0, 0)
    lcd.afficher("{:<16}".format(ligne1))

    lcd.position(0, 1)
    lcd.afficher("{:<16}".format(ligne2))


# ---------- Démarrage : état de repos ----------
commander(False)

afficher("Preparation", "des capteurs")
time.sleep(config.PRECHAUFFAGE_S)


# ---------- Mesure de la référence ----------
ref_temp = 0                             # température de référence
ref_fumee = 0                            # fumée de référence
reference_ok = False                     # devient True quand la référence est acceptée

while not reference_ok:                  # on recommence tant que la référence est refusée
    afficher("Calibration", "air normal")
    somme_temp = 0                       # somme des températures
    liste_fumee = []                     # toutes les valeurs de fumée, pour juger la stabilité
    nb = 0                               # nombre de mesures réussies

    while nb < config.NB_MESURES_REF:
        try:
            capteur.measure()
            somme_temp += capteur.temperature()
            liste_fumee.append(lire_fumee())
            nb += 1
        except OSError:
            print("Erreur de lecture du DHT22, nouvel essai")
        time.sleep(config.PAUSE_S)

    ref_temp = somme_temp / nb                       # moyenne des températures
    ref_fumee = sum(liste_fumee) / nb                # moyenne de la fumée
    variation = max(liste_fumee) - min(liste_fumee)  # écart entre la plus grande et la plus petite valeur

    if ref_fumee > config.REF_FUMEE_MAX or variation > config.REF_STABILITE:
        print("Référence refusée : fumée =", ref_fumee, "| variation =", variation)
        afficher("Attente capteur", "stabilisation")    # le capteur chauffe encore ou l'air est chargé
    else:
        reference_ok = True                              # référence acceptée

print("Référence : temp =", ref_temp, "| fumée =", ref_fumee)

print("Calibration terminée après", time.ticks_diff(time.ticks_ms(), debut) // 1000, "s")

# ---------- Boucle principale ----------
confirmations = 0
alerte = False

while True:
    try:
        capteur.measure()
        temperature = capteur.temperature()

    except OSError:
        print("Erreur de lecture du DHT22")
        time.sleep(config.PAUSE_S)
        continue

    fumee = lire_fumee()

    # Seuils avec hystérésis
    if alerte:
        seuil_temp = ref_temp + config.ECART_TEMP - config.HYST_TEMP
        seuil_fumee = ref_fumee + config.ECART_FUMEE - config.HYST_FUMEE
    else:
        seuil_temp = ref_temp + config.ECART_TEMP
        seuil_fumee = ref_fumee + config.ECART_FUMEE

    chaud = temperature >= seuil_temp
    enfume = fumee >= seuil_fumee

    if chaud and enfume:
        confirmations += 1
    else:
        confirmations = 0

    alerte = confirmations >= config.CONFIRMATIONS

    # Commande du relais, du servo et du buzzer
    commander(alerte)

    # Affichage LCD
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

    print(
        "T =", temperature,
        "(seuil", seuil_temp, ") | F =", fumee,
        "(seuil", seuil_fumee, ") | alerte =", alerte
    )

    time.sleep(config.PAUSE_S)


