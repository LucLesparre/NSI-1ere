from turtle import *  #import du module turtle

from pygame import mixer #charge la fonction mixer du module pygame

mixer.init()
mixer.music.load('mu.wav')#charge le fichier musique
mixer.music.play()#lance la musique

goto(0, 0)  #positionne le turtle au centre de l'écran
speed(5)  #règle la vitesse à 50
bgcolor('#333')  #met l'arrière plan en une couleur sombre agréable aux yeux


def grandRond():  #fonction permettent de faire le plus grand rond
  sety(-200)  #positionne le turtle en bas du cercle
  color('red', 'red')  #permet de colorier le cercle en rouge
  begin_fill()  #fonction permettant de remplir le cerlce
  circle(200, 360)  #permet de faire un cercle de 200 de rayon et 360 degrès
  end_fill()  #permet d'arrêter le remplissage


def moyenRond():  #fonction dessinant le cercle blanc
  sety(-155)  #permet de se positionner en coordonnée y(-155)
  setx(0)  #permet de se positionner en coordonnée x 0
  color('white', 'white')  #permet de colorier le cercle en blanc
  begin_fill()  #fonction permettant de remplir le cerlce
  circle(155, 360)  #permet de faire un cercle de 155 de rayon et 360 degrès
  end_fill()  #permet d'arrêter le remplissage


def petitRond():  #fonction qui permet de faire le petit rond rouge
  sety(-110)  #permet de se positionner en coordonnée y(-110)
  color('red', 'red')  #permet de colorier le cercle en rouge
  begin_fill()  #fonction permettant de remplir le cerlce
  circle(110, 360)  #permet de faire un cercle de 110 de rayon et 360 degrès
  end_fill()  #permet d'arrêter le remplissage


def rondBleu():  #fonction qui permet de faire le petit rond bleu
  sety(-65)  #permet de se positionner en coordonnée y(-65)
  color('blue', 'blue')  #permet de colorier le cercle en bleu
  begin_fill()  #fonction permettant de remplir le cerlce
  circle(65, 360)  #permet de faire un cercle de 65 de rayon et 360 degrès
  end_fill()  #permet d'arrêter le remplissage


def etoile():  #fonction réalisant l'étoile centrale
  seth(18)  #s'oriente à 18°
  color('white', 'white')  #permet de colorier le cercle en blanc
  begin_fill()  #fonction permettant de remplir le cerlce
  for i in range(6):  #boucle qui réalise les contours de l'étoile
    fd(123.64)  #avancer de 123.64 pixels
    right(144.0)  #tourner de 144 degrès vers la droite
  end_fill()  #permet d'arrêter le remplissage
  goto(26.83, 0)  #permet de se positionner aux coordonnées x(26.83) et y(0)
  begin_fill()  #fonction permettant de remplir le cerlce
  for i in range(6):
    #boucle qui permet de réaliser l'hexagone du centre de l'étoile afin de le remplir
    fd(29.19)  #avancer de 29.19 pixels
    rt(72)  #tourner de 72 degrès vers la droite
  end_fill()  #permet d'arrêter le remplissage


def lettreC():  #fonction réalisant la lettre 'C'
  speed(50)  #règle la vitesse à 50
  up()  #lever le stylo
  goto(-230, 110)  #permet de se positionner aux coordonnées x(-230) et y(110)
  seth(180)  #s'orienter à 180°
  for i in range(30):  #boucle permettant de faire plusieurs arc de cercle côte à côte pour former le 'C'
    down()  #poser le stylo
    circle(100 + i,190)  #permet de faire un cercle de 100+i de rayon et 190 degrès
    up()  #lever le stylo
    goto(-230, 110 +i)  #permet de se positionner aux coordonnées x(-230) et y(110+i)
    seth(180)  #s'orienter vers la gauche


def lettreA():
  """fonction réalisant la lettre 'A'
  """
  goto(204, -80)  #permet de se positionner aux coordonnées x(204) et y(-80)
  seth(63)  #s'orienter à 63°
  for i in range(20):#boucle permettant de faire plusieurs traits pour faire un 'A'
    up()  #lever le stylo
    goto(204, -80 -i * 2)  #permet de se positionner aux coordonnées x(204) et y(-80-i*2)
    seth(63)  #s'orienter à 63°
    down()  #baisser le stylo
    fd(200)  #avancer de 200 pixels
    rt(127)  #tourner de 127° vers la droite
    fd(200)  #avancer de 200 pixels
    up()  #lever le stylo
    goto(249,-3 - i)  #permet de se positionner aux coordonnées x(249) et y(-3-i)
    seth(0)  #s'orienter à 0° (à l'Est)
    down()  #baisser le stylo
    fd(90 + (i / 2))  #avancer de 90+(i/2)


def start():
  """
  fonction lançant toutes les autres
  """

  grandRond()
  moyenRond()
  petitRond()
  rondBleu()
  goto(-63, 0)  #permet de se positionner aux coordonnées x(-63) et y(0)
  etoile()
  pensize(3)
  lettreC()
  lettreA()
  pensize(1)


start()  #démarrage du programme

from logo import *  #importe toutes les fonctions du fichier logo.py

start_logo()  #lance la fonction de démarrage du second fichier

from os import system

system('pause')