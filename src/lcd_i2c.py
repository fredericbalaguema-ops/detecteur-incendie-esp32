from machine import I2C   # outil pour parler en I2C
import time               # pour les pauses

class LcdI2C:
    # Bits de la puce PCF8574 (organisation habituelle des modules LCD I2C)
    RS = 0x01        # bit 0 : 0 = commande, 1 = caractère
    EN = 0x04        # bit 2 : le « top » qui fait lire l'écran
    LUMIERE = 0x08   # bit 3 : rétroéclairage allumé

    def __init__(self, i2c, adresse):
        self.i2c = i2c            # le bus I2C déjà créé
        self.adresse = adresse    # adresse du module (ex. 0x27)
        time.sleep_ms(50)         # laisse à l'écran le temps de démarrer

        # Séquence d'initialisation : on force le mode 4 bits
        self._quartet(0x30)
        time.sleep_ms(5)
        self._quartet(0x30)
        time.sleep_ms(1)
        self._quartet(0x30)
        self._quartet(0x20)       # passe en mode 4 bits

        self.commande(0x28)       # 2 lignes, caractères 5x8 points
        self.commande(0x0C)       # écran allumé, curseur invisible
        self.commande(0x06)       # le curseur avance vers la droite
        self.effacer()            # écran vide

    def _ecrire(self, octet):
        # envoie un octet au module, avec le rétroéclairage allumé
        self.i2c.writeto(self.adresse, bytes([octet | self.LUMIERE]))

    def _quartet(self, valeur, mode=0):
        # envoie 4 bits (placés dans la moitié haute de l'octet) puis fait « le top » EN
        donnee = (valeur & 0xF0) | mode
        self._ecrire(donnee | self.EN)   # EN à 1
        time.sleep_us(2)
        self._ecrire(donnee)             # EN à 0 : l'écran lit les 4 bits
        time.sleep_us(50)

    def _octet(self, octet, mode):
        # un octet = deux quartets : d'abord les 4 bits forts, puis les 4 bits faibles
        self._quartet(octet & 0xF0, mode)
        self._quartet((octet << 4) & 0xF0, mode)

    def commande(self, c):
        self._octet(c, 0)                # RS = 0 : c'est une commande
        if c == 0x01 or c == 0x02:       # effacer et retour au début sont lents
            time.sleep_ms(2)

    def effacer(self):
        self.commande(0x01)              # commande « efface tout l'écran »

    def position(self, colonne, ligne):
        # la ligne 0 commence à l'adresse 0x00 de l'écran, la ligne 1 à 0x40
        adresse = colonne + (0x40 if ligne == 1 else 0x00)
        self.commande(0x80 | adresse)    # commande « place le curseur ici »

    def afficher(self, texte):
        for caractere in texte:
            self._octet(ord(caractere), self.RS)   # RS = 1 : c'est un caractère à afficher
