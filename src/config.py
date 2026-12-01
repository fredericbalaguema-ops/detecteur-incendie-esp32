# Réglages du détecteur : on modifie les valeurs ici, sans toucher au reste du code

RELAIS_ACTIF = 1        # niveau qui active le relais (à passer à 0 si le vrai module s'active à 0)

ANGLE_OUVERT = 90       # angle du servo quand la trappe est ouverte (en degrés)
ANGLE_FERME = 0         # angle du servo quand la trappe est fermée

PRECHAUFFAGE_S = 60    # attente avant la référence (simulation) ; à passer à 60 ou plus sur le vrai MQ-2
NB_MESURES_REF = 5      # nombre de mesures moyennées pour la référence (air normal)
PAUSE_S = 2             # secondes entre deux mesures (le DHT22 ne va pas plus vite)

ECART_TEMP = 4.0        # °C au-dessus de la référence pour considérer qu'il fait trop chaud
HYST_TEMP = 1.5         # °C : une fois en alerte, on repasse en normal sous (ECART_TEMP - HYST_TEMP)

ECART_FUMEE = 1000      # unités du capteur au-dessus de la référence pour considérer qu'il y a de la fumée
HYST_FUMEE = 300        # même principe d'hystérésis pour la fumée

CONFIRMATIONS = 2       # nombre de tours de suite où chaleur ET fumée doivent être vraies

REF_FUMEE_MAX = 600     # au-dessus, la référence est refusée (capteur en chauffe ou air chargé) ; air propre mesuré : environ 150
REF_STABILITE = 30      # variation maximale (max - min) tolérée pendant la calibration (bruit stable mesuré : environ 5)
