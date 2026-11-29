from machine import Pin, ADC   # outils pour lire une tension analogique
import time                    # pour les pauses

mq2 = ADC(Pin(34))             # sortie du MQ-2 sur GPIO 34
mq2.atten(ADC.ATTN_11DB)       # lecture de 0 à 3,3 V

while True:                    # boucle infinie
    total = 0                  # somme des lectures
    mini = 4095                # plus petite valeur vue
    maxi = 0                   # plus grande valeur vue
    for i in range(20):        # 20 lectures par seconde
        v = mq2.read()         # lit le capteur
        total += v             # ajoute à la somme
        if v < mini:           # si c'est la plus petite jusqu'ici
            mini = v           # on la retient
        if v > maxi:           # si c'est la plus grande jusqu'ici
            maxi = v           # on la retient
        time.sleep_ms(50)      # attend 50 ms entre deux lectures
    print("Moyenne :", total // 20, "| min :", mini, "| max :", maxi)   # affiche le résultat
