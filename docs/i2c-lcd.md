# L'écran LCD I2C : fonctionnement

## Ce que c'est

Un écran LCD 16x2 affiche 2 lignes de 16 caractères. Il contient un contrôleur (HD44780) qui reçoit des commandes et des caractères. Branché directement, il demande une dizaine de fils.

Le module « I2C » est une petite carte soudée au dos de l'écran. Sa puce (PCF8574) reçoit les données sur 2 fils et les redistribue sur les broches de l'écran.

## Le bus I2C

- SDA transporte les données, SCL transporte l'horloge qui rythme leur envoi.
- Plusieurs composants peuvent partager ces 2 fils. Chacun a une adresse : l'ESP32 envoie « adresse + données » et seul le composant concerné réagit.
- Pour ces modules LCD, l'adresse est le plus souvent 0x27, parfois 0x3F. Le code la lit avec i2c.scan().
- Sur l'ESP32, broches utilisées dans ce projet : SDA = GPIO 21, SCL = GPIO 22.

## Parler à l'écran

- L'écran fonctionne en mode 4 bits : chaque octet est envoyé en deux morceaux de 4 bits.
- À chaque morceau, le signal EN (enable) passe à 1 puis à 0 : c'est ce « top » qui dit à l'écran de lire.
- Le signal RS indique la nature de l'octet : 0 = commande (par exemple effacer l'écran), 1 = caractère à afficher.
- Avant tout affichage, l'écran doit recevoir une séquence d'initialisation (mode 4 bits, 2 lignes, écran allumé, curseur masqué).
- Positions : la ligne 0 commence à l'adresse 0x00, la ligne 1 à l'adresse 0x40. La commande 0x80 + adresse place le curseur.

## Dans ce projet

- Pilote : src/lcd_i2c.py
- Adresse trouvée en simulation Wokwi : 0x27
- Les accents et le symbole ° ne sont pas affichés : l'écran ne gère pas tous les caractères.

## À vérifier sur le vrai montage

- L'adresse réelle du module (résultat de i2c.scan()).
- Si l'écran est allumé mais sans texte, régler le contraste avec la vis du module.
