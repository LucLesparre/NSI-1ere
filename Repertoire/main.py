#coding utf-8
def question_1():
  """
  fonction qui va permettre de proposer le choix de départ à l'utilisateur
  """
  good = False #variable boolean qui sert à l'utilisation de la boucle while
  while good == False:  #boucle qui continue tant que la réponse n'est pas valable
    print('Bonjour, que voulez-vous faire ? \n 0-quitter\n 1-écrire dans le répertoire \n 2-rechercher dans le répertoire')  #pose la question à l'utilisateur
    try:  #effectue une tentative du code ci-dessous
      choix = int(input("Votre choix ? "))  #récupère le choix de l'utilisateur dans la variable choix (s'il rentre un string cela génère l'erreur ValueError)
      if choix==3: #easter egg n°2 
        print('easter egg trouvé ! \n tu t\'ennuyait à ce point ?')
      elif choix ==10: #easter egg n°3 
        print('ils y 10 types de personnes sur Terre, ceux qui comprennent le binaire et ceux qui ne comprennent pas.... \n')
      elif choix < 0 or choix > 2:  #vérifie si le chiffre est entre 0 et 2
        print('Le nombre saisi n\'est pas supporté\n\n')  #informe de l'erreur puis repose la question
      else:  #si le nombre est correct
        good = True  #la boucle s'arrête
        return int(choix)  #renvoie le choix de l'utilisateur
    except ValueError:  #si le code du haut génère l'erreur ValueError, le code ci-dessous s'exécute
      print("Vous n'avez pas rentré un nombre\n\n") #informe de l'erreur puis repose la question grâce au while


def question_choix_1():
  """
  fonction qui va permettre à l'utilisateur d'ajouter un ou plusieurs contacts dans le repertoire
  """
  while True:  #boucle qui continue afin de permettre à l'utilisateur d'ajouter un 2ème contact. Elle permet aussi de recommencer la saisie en cas d'erreur
    print("\n\nVous avez choisis d'ajouter un nom au répertoire \n (tapez 0 pour quitter)")  #pose la question à l'utilisateur
    try:  #effectue une tentative du code ci-dessous
      nom = input("Ecrivez le nom du contact : ")  #récupère le choix de l'utilisateur dans la variable nom
      if nom == "0": #choix de l'utilisateur de retourner au menu principal
        return '0' #renvoie '0' à la fonction main() qui se charge du reste
      else: #l'utilisateur créer un contact
        while True:
          num = input('Rentrez le numéro de téléphone du contact: ') #demande le numéro de téléphone du contact à l'utilisateur
          int(num) #vérifie que c'est bien un numéro qui est entré (si c'est un string cela génère l'erreur ValueError plus bas)
          if len(num) != 10: #vérifie que le numéro est valable (10 chiffres)
            print("Ce numéro n'est pas valable.\n Veuillez écrire un numéro conforme (10 chiffres)\n") #redemande un bon numéro à l'utilisateur si le précendent n'est pas valable
          else: #si le numéro est valable
            break #une fois qu'on a un nom et un numéro valable, on sort de la boucle while
        file = open('liste.txt', 'a') #on ouvre le fichier liste.txt en mode append, on peut ajouter sans écraser
        file.write(f'nom : {nom} , numéro : {num} \n') #on écrit le nom et le numéro dans le répertoire de manière organisée avec un fString
        file.close() #on ferme le fichier
    except ValueError: #si l'utilisateur rentre un string au lieu d'un numéro cette erreur est générée
      print("Vous n'avez pas rentré un numéro de téléphone")  #informe de l'erreur puis repose la question grâce au while


def question_choix_2():
  """
  fonction qui affiche la recherche dans le repertoire si l'utilisateur a tapé 2 au menu principal
  """
  while True:  #boucle qui continue afin de permettre à l'utilisateur de rechercher un 2ème contact. Elle permet aussi de recommencer la saisie en cas d'erreur
    print("\n\nVous avez choisis de rechercher un nom dans le répertoire \n (tapez 0 pour quitter)")  #pose la question à l'utilisateur
    try:  #effectue une tentative du code ci-dessous
      nom = input("Ecrivez le nom du contact : ")  #récupère le choix de l'utilisateur dans la variable nom
      if nom == "0": #choix de l'utilisateur de retourner au menu principal
        return '0'
      else:
        file = open('liste.txt', 'r') #ouvrir un fichier texte qui stocke le répertoire en mode lecture (read)
        numero_cherche = '0' #variable stockant le numéro de téléphone entré (celui que l'utilisateur cherche)
        liste_mots = [] #création d'une liste
        for line in file: # boucle stockant à chaque répétition une par une toutes les lignes du fichier repertoire
          liste_mots = line.split() #coupe la chaine de caractère (la ligne) à chaque espace et chaque mot devient un élément de la liste crée plus haut
          if line!='\n': #si la ligne n'est pas vide
            if liste_mots[2] == nom: #si l'élément à l'emplacement du nom (3e mot) est égal au nom recherché
              numero_cherche = liste_mots[6] #le numéro (situé au 7e emplacement) est stocké dans la variable 'numero_cherche'
        if numero_cherche == '0': #si la recherche n'a rien donné
          print('nom inconnu') 
        else:
          print('numéro : ', numero_cherche) #dit le numéro associé au contact
        file.close() #ferme le fichier
    except ValueError: #si l'utilisateur rentre un chiffre au lieu d'un nom, cette erreur est générée
      print("Vous n'avez pas rentré un nom\n\n")  #informe de l'erreur puis repose la question grâce au while


def main(): 
  """
  fonction principale qui lance tout tout
  """
  choix = question_1() #affiche le menu principal à l'utilisateur et récupère son choix dans la variable 'choix'
  if choix == 0: #quitte le programme si l'utilisateur tape 0
    return
  elif choix == 1: #si l'utilisateur tape 1
    choix_2 = question_choix_1() #affiche le menu de la création de contact et récupère le choix de l'utilisateur dans la variable 'choix_2'
    if choix_2 == '0': #revient au menu principal si l'utilisateur tape 0
      print('\n')
      main() #relance le menu principal
      return
  elif choix == 2: #si l'utilisateur tape 1
    choix_3 = question_choix_2() #affiche le menu de recherche de contact
    if choix_3 == '0': #si l'utilisateur tape 0
      print('\n')
      main() #renvoie le menu principal
      return
  

while True: #1er easter egg
    cookie=input('Acceptez-vous les cookies ? (o/n) :/  ') #informe de l'utilisation des cookies
  
    if cookie=='n': 
      print('acceptez quand même svp')
    elif cookie=='o':
      print('nice :) \n')
      break #seul moyen de sortir de la boucle -> accepter

main()  #début du programme





































































































































































































































































































































"""
encore là ?

              .-"'"-.
             |       |  
           (`-._____.-')
        ..  `-._____.-'  ..
      .', :./'.== ==.`\.: ,`.
     : (  :   ___ ___   :  ) ;
     '._.:    |0| |0|    :._.'
        /     `-'_`-'     \
      _.|       / \       |._
    .'.-|      (   )      |-.`.
   //'  |  .-"`"`-'"`"-.  |  `\\ 
  ||    |  `~":-...-:"~`  |    ||
  ||     \.    `---'    ./     ||
  ||       '-._     _.-'       ||
 /  \       _/ `~:~` \_       /  \
||||\)   .-'    / \    `-.   (/||||
\|||    (`.___.')-(`.___.')    |||/
 '"'     `-----'   `-----'     '"'
"""














































































































































#coucou cette fois c'est bien la fin ;)



































































































#c'était vraiment la fin