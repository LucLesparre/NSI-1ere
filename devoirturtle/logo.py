from turtle import *  #import du module turtle


def transition():
  """
  fonction qui permet de donner une transition avec le dessin précédent grâce à un cercle de taille croissante
  """
  penup()  #lève le stylo
  goto(0, 0)  #permet de se positionner aux coordonnées x(0) et y(0)
  color('black')  #remplir l'écran en noir
  speed(0)  #règle la vitesse à 0
  pensize(5)  #règle la grosseur du trait du stylo à 5
  pendown()  #baisse le stylo
  for i in range(
      40):  #boucle permettant de faire l'illusion d'un cercle grandissant
    dot(i**2)


def cercle():
  """
  fonction qui trace le grand cercle blanc et le colorie en rouge
  """
  pensize(10)  #règle la grosseur du trait du stylo à 10
  setposition(0, -280)  #place le stylo en x(0) et y(-280)
  pendown()  #baisse le stylo
  begin_fill()  #fonction permettant de remplir le cerlce
  color('red')  #remplir le cercle en rouge
  pencolor('white')  #met la couleur du stylo en blanc
  circle(300, 360)  #permet de faire un cercle de 300 de rayon et 360 degrès
  end_fill()  #permet d'arrêter le remplissage
  penup()  #lève le stylo


def cercle2():
  """
  fonction qui permet de colorier le centre du cercle en noir
  """
  pensize(2)  #règle la grosseur du trait du stylo à 2
  setposition(0, -230)  #place le stylo en x(0) et y(-230)
  pendown()  #baisse le stylo
  begin_fill()  #fonction permettant de remplir le cerlce
  color('black')  #remplir le cercle en noir
  circle(250, 360)  #permet de faire un cercle de 250 de rayon et 360 degrès
  end_fill()  #permet d'arrêter le remplissage
  penup()  #lève le stylo


def dessin_A():
  """
  fonction qui trace les contours du A
  """
  seth(180)  #oriente le stylo en 180
  setposition(30, -110)  #place le stylo en x(30) et y(-110)
  pendown()  #baisse le stylo
  begin_fill()  #fonction permettant de remplir le cerlce
  color('red')  #couleur du pinceau et du remplissage en rouge
  pensize(10)  #règle la grosseur du trait du stylo à 10
  pencolor('white')  #couleur du pinceau en blanc
  backward(23)  #reculer de 23 pixels
  fd(123)  #avancer de 123 pixels
  left(60)  #tourner de 60 degrès vers la gauche
  fd(220)  #avancer de 220 pixels
  right(60)  #tourner de 60 degrès vers la droite
  fd(100)  #avancer de 100 pixels
  right(117)  #tourner de 117 degrès vers la droite
  fd(710)  #avancer de 710 pixels
  right(63)  #tourner de 63 degrès vers la droite
  fd(110)  #avancer de 110 pixels
  right(90)  #tourner de 90 degrès vers la droite
  fd(510)  #avancer de 510 pixels
  right(90)  #tourner de 90 degrès vers la droite
  fd(100)  #avancer de 100 pixels
  right(90)  #tourner de 90 degrès vers la droite
  fd(70)  #avancer de 70 pixels
  end_fill()  #permet d'arrêter le remplissage
  penup()  #lève le stylo


def triangle_central():
  """
  fonction qui trace le triangle central de la lettre A
  """
  pensize(10)  #règle la grosseur du trait du stylo à 10
  setposition(53, -40)  #place le stylo en x(53) et y(-40)
  pendown()  #baisse le stylo
  begin_fill()  #fonction permettant de remplir le cerlce
  color('black')  #remplir le triangle en noir
  pencolor('white')  #met la couleur du stylo en blanc
  left(90)  #tourner de 90 degrès vers la gauche
  forward(100)  #avancer de 100 pixels
  right(115)  #tourner de 115 degrès vers la droite
  forward(250)  #avancer de 250 pixels
  right(157)  #tourner de 157 degrès vers la droite
  forward(227)  #avancer de 227 pixels
  end_fill()  #permet d'arrêter le remplissage


def fleche():
  """
  fonction qui trace la fleche du logo
  """
  backward(80)  #reculer de 80 pixels
  left(42)  #tourner de 42 degrès vers la gauche
  forward(147)  #avancer de 147 pixels
  right(83)  #tourner de 83 degrès vers la droite
  forward(140)  #avancer de 140 pixels


def start_logo():
  """
  fonction qui appelle les fonctions de transition et de tracé
  """
  transition()

  bgcolor('black')  #met l'arrière-plan en noir

  speed(0)  #règle la vitesse à 0
  penup()  #lève le crayon

  cercle()
  cercle2()
  speed(3)
  dessin_A()
  triangle_central()
  fleche()
  hideturtle()
