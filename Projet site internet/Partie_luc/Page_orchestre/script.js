alert('Pensez à autoriser la lecture automatique des médias dans votre navigateur ! Sinon, vous pouvez lancer la musique de fond par vous-même depuis le bouton en haut à droite de la page'); //informe de la présence d'une musique de fond
var audio = new Audio('audio.mp3'); //importe le fichier audio 'American Patrol de Glen Miller'
audio.loop = true; //active la lecture en boucle 
audio.play(); //lance la musique
$('document').ready(function() { //lorsque la page a fini de charger
  $('#image').css('height', $(window).height() - 50 + 'px'); //on règle la hauteur (et donc automatiquement la largeur) de l'image svg en fonction de la taille de l'écran
  $('#image').css('left', ($(window).width() - 50 - $('#image').width()) / 2 + 'px'); //on règle la position de l'image par rapport à la gauche en fonction de la taille de l'image et de l'écran

  $('.i1').on("click", function() { //on ajoute un event click sur les musiciens trombonistes
    $('.trombone').css('display', 'block'); //lorsqu'on clique sur un tromboniste, cela change la propriété css display de la mini-fenêtre => donc ça l'affiche
  });

  $('.i2').click(function() { //on ajoute un event click sur les musiciens saxophonistes
    $('.sax').css('display', 'block'); //lorsqu'on clique sur un saxophoniste, cela change la propriété css display de la mini-fenêtre => donc ça l'affiche
  });

  $('.i3').click(function() { //on ajoute un event click sur les musiciens trompettistes
    $('.trompette').css('display', 'block'); //lorsqu'on clique sur un trompettistes, cela change la propriété css display de la mini-fenêtre => donc ça l'affiche
  });

  $('.croix').click(function() { //on ajoute un event click sur les musiciens trompettistes
    $('.trombone').css('display', 'none');
    $('.trompette').css('display', 'none'); //cest trois lignes permettent de faire disparaître toutes les fenêtres
    $('.sax').css('display', 'none');
  });
});



//avant de trouver ce système d'event j'avais essayé de faire un système de detection de survol...
//je l'ai laissé mais c'était un petit peu foireux

/*setInterval(function() {
  $('path').each(function() {
    let check=false;
    if ($(this).css('fill') != 'rgb(0, 0, 0)') {

      if ($(this).attr('class') == "i1") {
        console.log('test');
        $('.trompette').css('display', 'none');
        $('.sax').css('display', 'none');
        $('.trombone').css('display', 'block');
        check=true;
      }
      else if ($(this).attr('class') == "i2") {
        $('.trombone').css('display', 'none');
        $('.trompette').css('display', 'none');
        $('.sax').css('display', 'block');
        check=true;
      }
      else if ($(this).attr('class') == "i3") {
        $('.trombone').css('display', 'none');
        $('.sax').css('display', 'none');
        $('.trompette').css('display', 'block');
        check=true;
      }
      
    }
    else if (check==false) {
        console.log('aha');
        $('.trombone').css('display', 'none');
        $('.trompette').css('display', 'none');
        $('.sax').css('display', 'none');
      }
  })
}, 10)*/

function lancer_musique() { 
  //fonction qui permet de relancer la musique de fond
  audio.play();
}

function stopper_musique() {
  //fonction qui permet de mettre en pause la musique de fond
  audio.pause()
}