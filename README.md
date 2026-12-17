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
    - * ba293a7 (origin/victoire, victoire) modification fonctions de victoires (+ check grille pleine)
    - * e01f3e9 (HEAD -> main, origin/main, origin/HEAD) questions répondues git status premiere ligne nouvelle branche
- Combien de commits la branche `victoire` a-t-elle d'avance sur `main` ?
    - (`git rev-list --count main..victoire`) -> 1
- Décrivez brièvement, avec vos propres mots, pourquoi Git refuse.
    - Car la branche est distincte de la principale, il y en a plusieurs, il faut donc spécifier sur quelle branche on veut push: `git push -u origin victoire`
- Notez les lignes qui commencent par `remote:` dans la réponse de Git:
    - `remote: Resolving deltas: 100% (1/1), done.`
- Sur la page principale, le fichier git_tac_toe.py contient-il vos conditions de
victoire ? Pourquoi ?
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