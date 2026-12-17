# Git Tac Toe
## Par Gamer-Leco et Doublonespion86
### Tic tac toe en Git avec Github

---

# Questions :
- Combien de branches voyez-vous ?
    - Une seule : * main
- Que signifie l'astérisque * ?
    - Il signifie qu'on se trouve actuellement sur cette branche (main)
- Que vous indique maintenant la première ligne de `git status` ?
    - Elle indique `On branch victoire`
- Où se trouvent les étiquettes `main`, `origin/main`, `victoire` ?
    - Dans des commits
    - \* ba293a7 (origin/victoire, victoire) modification fonctions de victoires (+ check grille pleine)
    - \* e01f3e9 (HEAD -> main, origin/main, origin/HEAD) questions répondues git status premiere ligne nouvelle branche
- Combien de commits la branche `victoire` a-t-elle d'avance sur `main` ?
    - (`git rev-list --count main..victoire`) -> 1
- Décrivez brièvement, avec vos propres mots, pourquoi Git refuse.
    - Car la branche est distincte de la principale, il y en a plusieurs, il faut donc spécifier sur quelle branche on veut push: `git push -u origin victoire`
- Notez les lignes qui commencent par `remote:` dans la réponse de Git:
    - `remote: Resolving deltas: 100% (1/1), done.`
- Sur la page principale, le fichier git_tac_toe.py contient-il vos conditions de victoire ? Pourquoi ?
    - Non, on se trouve sur la branche `main` et pas `victoire`.
- Combien de commits contient la PR ?
    - 4
- Dans Files changed, que signifient les lignes en vert et en rouge ?
    - On voit les lignes modifiés entre les deux branches et on voit ce qui a été ajouté (vert) et enlevé (rouge).
- Dans la liste de `git branch -a`, quelle différence faites-vous entre `victoire` et `origin/victoire` ?
    - Elles sont en remote et donc pas encore à jour du côté du développeur B.
- Que constatez-vous ? Avez-vous dû créer une nouvelle PR ?
    - Non, ça se trouve dans la même PR.
- Sur la page principale du dépôt, le fichier tictactoe.py de main contient-il maintenant les conditions de victoire ?
    - Oui
- Combien de cases parcourt la fonction `grille_pleine()` à chaque appel ?
    - 9 cases
- Combien de fois est-elle appelée pendant une partie ?
    - 9 fois pour l'instant
- Combien de coups au maximum peut durer une partie de tic tac toe ?
    - 9
- Votre programme sait-il déjà combien de coups ont été joués ? Si non, comment pourrait-il le savoir sans parcourir la grille ?
    - Non, on pourrait utiliser une variable qui diminue ou augmente.
- Avez-vous encore besoin de `grille_pleine()` si vous connaissez le nombre de coups joués ?
    - Bien sûr que non, car lorsque la variable atteindra 0 ou 9, selon l'utilisation, on saura que la grille est pleine car 9 coups pour 9 cases de la grille.
- Combien de lignes fait-elle ? Voyez-vous des morceaux de code presque identiques répétés plusieurs fois ?
    - Environ 15 lignes. Non, pas de morceaux de codes presque identiques.
- Combien d'alignements gagnants existe-t-il sur une grille 3 × 3 ?
    - 8 : `1-2-3` `4-5-6` `7-8-9` `1-4-7` `2-5-8` `3-6-9` `1-5-9` `3-5-7`
- Après un coup, tous ces alignements peuvent-ils avoir changé ? Lesquels faut-il vraiment vérifier si le joueur vient de jouer la case 5 ? La case 1 ? La case 2 ?
    - En soi, oui, car il n'est plus nécessaire de tout vérifier.
    - Case 5 : `4-5-6` `2-5-8` `1-5-9` `3-5-7`
    - Case 1 : `1-2-3` `1-4-7` `1-5-9`
    - Case 2 : `1-2-3` `2-5-8`
- Faut-il vérifier les alignements pour les deux joueurs, ou seulement pour celui qui vient de jouer ?
    - Non, il faut seulement vérifier les alignements pour le joueur qui vient de jouer avec sa position.
- Quelle que soit la case jouée, combien d'alignements faut-il vérifier au maximum après un coup ?
    - 4 au maximum