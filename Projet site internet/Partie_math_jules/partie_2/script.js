function change_couleur() {
  var paragraphe = document.getElementById("best"); //range l'élément avec l'id "best" dans la variable paragraphe
  if (paragraphe.style.color=='' || paragraphe.style.color=='red') { //si la couleur du texte est rouge
    paragraphe.style.color='blue'; //on la met en bleu
  } 
  else { //si elle n'est pas rouge
    paragraphe.style.color='red'; //on la remet en rouge
  }
}
//change la couleur du texte avec un bouton 