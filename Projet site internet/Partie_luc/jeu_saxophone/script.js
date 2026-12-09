var score = 0; //variable qui compte le score du joueur

$(document).ready(function() { //lorsque la page a finit de charger
  saxo = $('.saxo'); //on place l'élément de la class saxo dans la variable saxo

  var score_boucle = setInterval(function() { // on crée une boucle qui va actualiser le score toutes les 500 milli-secondes
    $('.score').html(score + 1); //on affiche ce score +1 dans le div prévu à cet effet
  }, 500)
});

var secure = 1; //on crée une variable secure afin d'éviter les glitch de saut infini


$(document).keydown(function(e) { //on ajoute un event keydown qui surveille les actions du clavier
  if (e.which == 38 || e.which == 32) { //si les touches cliquées sont la flèche du haut (38) ou la barre espace (32) 

    if (secure == 1) { //secure est à 1 lorsque le sax est au sol
      secure = 0; //le sax est en l'air donc secure=0 => le joueur ne peut plus sauter

      var saut_montee = setInterval(function() { //on crée une boucle qui va faire monter le sax
        saxo.css('top', saxo.offset().top - 8 + 'px'); //à chaque retour de boucle on réduit la distance qui sépare le sax du haut de 8px. 
      }, 10);//10ms => 100fps
      setTimeout(function() { clearInterval(saut_montee); }, 750); //on attend 750ms avant de stopper la boucle qui fait monter le sax. On arrête le setInterval() grâce au clearInterval()
      setTimeout(function() { //au bout des 750ms de montée il faut faire redescendre le sax
        var saut_descente = setInterval(function() { //donc on crée une autre boucle de 100 fps aussi qui va le faire descendre
          saxo.css('top', saxo.offset().top + 8 + 'px'); //à chaque retour de boucle on augmente la distance qui sépare le sax du haut de 8px. 
        }, 10);
        setTimeout(function() { clearInterval(saut_descente); secure = 1; }, 750);//on attend de même 750ms avant d'arrêter la chute grâce au clearInterval()
        //on remet secure=1 afin que le sax puisse ressauter par la suite
      }, 750)
    }
  }
});


function spawn_obstacle() {
  //fonction qui va faire apparaître les cactus dans le jeu
  var nb = Math.floor(Math.random() * 10); //on tire au hasard un nombre entre 1 et 10
  if (nb == 5) { //si le nombre est 5 => 1 chance sur 10 d'apparition
    $('body').append('<img src="cactus.png" class="cactus">'); //on fait apparaître l'image du cactus dans le html avec la class cactus => l'animation est prévue en css donc il bouge automatiquemeny
    setTimeout(function() { score += 7; }, 1000); //on attend 1s que le joueur ait sauté et on augmente le score de 7
  }
}

function despawn() {
  //fonction qui va supprimer les cactus une fois ceux-ci passés afin de limiter le lag
  $('.cactus').each(function() { //pour chaque cactus (.each()) 
    if (this.offsetLeft <= -200) { //on vérifie si la distance par rapport au bord gauche est bien inférieure à -200, autrement dit si le cactus est sorti entièrement de l'écran
      this.remove(); //auquel cas on supprime le cactus
    }

  })
}



var play = setInterval(function() { despawn(); spawn_obstacle() }, 500);
//cela fait spawn et dispawn les cactus toutes les 500ms


//boucle qui va vérifier en permanence les collisions 
setInterval(function() {
  $('.cactus').each(function() { //pour chaque cactus
    var char = {}; //variable qui va regrouper les infos du sax
    var ground = {}; //varible qui va recueillir les infos du $(this) autrement dit de chaque cactus

    char.Bottom = parseInt(saxo.offset().top) + parseInt(saxo.height()); //partie de la varible qui récupère la distance entre le haut de l'écran et le bas du sax
    char.Right = parseInt(saxo.offset().left) + parseInt(saxo.width()); //partie de la variable qui récupère la distance entre le bord gauche de l'écran et le côté droit du sax
    char.Left = parseInt(saxo.offset().left); //partie de variable qui contient la distance entre le bord gauche et le côté gauche du sax


    ground.Top = $(this).offset().top; //partie de variable qui récupère la distance entre le haut de l'écran et le haut du cactus
    ground.Left = $(this).offset().left; //partie de variable qui récupère la distance entre le bord gauche de l'écran et le côté gauche du cactus

    if (char.Right > ground.Left && ground.Top < char.Bottom && char.Left < ground.Left) {
      //...si le sax touche le cactus
      clearInterval(play); //on arrête de faire spawn des cactus => fin de la partie
      alert('Vous avez perdu LOOSER'); //on informe aimablement le joueur qu'il a perdu
      location.reload(); //on recharge la page pour recommencer la partie
    }
  })

}, 33); //33ms => 30fps