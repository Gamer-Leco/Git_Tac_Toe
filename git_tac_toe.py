# Projet : Git_Tac_Toe
# Auteurs : Ilan, Leo
# Cours : MA-24
# Version : 1.0

import random as r
import os
import time

title = "Git tac toe"

def clear_console():
  os.system("cls" if os.name == "nt" else "clear")


def start_game():
  global grid, player_x, player_o, turn, mode_play, game_state, score_x, score_o, computer

  grid = [str(i) for i in range(1, 10)]
  player_x = ""
  player_o = ""
  score_x = 0
  score_o = 0
  game_state = "running"
  turn = r.choice(["X", "O"])
  computer = False

  clear_console()
  print("----- " + title + " -----")
  input("\nAppuyez sur <Enter> pour commencer !")

  while True:
    clear_console()
    print("----- Menu -----\n")
    print("1. Joueur contre Joueur")
    print("2. Joueur contre ordinateur")
    print("3. Quitter\n")

    mode_play = input("Choisir un mode (1-3) : ")

    if mode_play in ["1", "2", "3"]:
      break

    print("\n[ERREUR] Choix invalide !")
    time.sleep(1.5)

  if mode_play == "3":
    return

  computer = mode_play == "2"

  if computer:
    player_x = input("\nEntrez votre nom (X) : ").strip()
    player_o = "Ordinateur"
  else:
    player_x = input("\nEntrez le nom du joueur X : ").strip()
    player_o = input("Entrez le nom du joueur O : ").strip()

  if not player_x:
    player_x = "Joueur 1"

  if not player_o:
    player_o = "Joueur 2"

  jouer_tour()


def check_victoire(player, pos):
  pos = int(pos)
  conditions = [
    (0, 1, 2),
    (3, 4, 5),
    (6, 7, 8),
    (0, 3, 6),
    (1, 4, 7),
    (2, 5, 8),
    (0, 4, 8),
    (2, 4, 6)
  ]
  if grid.count(player) >= 3:
    for a, b, c in conditions:
      if pos in (a, b, c) and grid[a] == grid[b] == grid[c] == player:
        return True
  return False

def computer_play():
  global coups
  available = [i for i in range(9) if grid[i] not in ["X", "O"]]

  if available:
    coups += 1
    choice = r.choice(available)
    print("\n[INFO] L'ordinateur a choisi la case "+str(choice+1)+".")
    time.sleep(1)
    grid[choice] = "O"
    return choice


def afficher_grille():
  print("----- Grille -----\n")

  for i in range(3):
    print(" | ".join(grid[i * 3:i * 3 + 3]))

    if i < 2:
      print("---------")

  print()


def end_game():
  global score_x, score_o, grid, turn, game_state

  clear_console()
  print("----- Fin de partie -----\n")
  print("Score :")
  print("X - " + str(score_x))
  print("O - " + str(score_o))

  if input("\nRecommencer ? (Y/N) : ").lower() == "y":
    grid = [str(i) for i in range(1, 10)]
    turn = r.choice(["X", "O"])
    game_state = "running"
    jouer_tour()
  else:
    clear_console()
    print("Merci d'avoir joué à " + title + " !")


def jouer_tour():
  global turn, game_state, score_x, score_o, winner, coups

  coups = 0

  while True:
    clear_console()
    afficher_grille()

    print("Score : X - " + str(score_x) + " / O - " + str(score_o))
    print("Joueurs : X - " + player_x + " / O - " + player_o)
    print()

    if game_state == "win":
      print("Victoire de " + (player_x if winner == "X" else player_o) + " (" + winner + ") !")

      if winner == "X":
        score_x += 1
      else:
        score_o += 1

      input("\nAppuyez sur <Enter> pour continuer...")
      end_game()
      return

    if game_state == "draw":
      print("Match nul !")
      input("\nAppuyez sur <Enter> pour continuer...")
      end_game()
      return

    if computer and turn == "O":
      print("L'ordinateur réfléchit...")
      time.sleep(1)
      position = computer_play()
      if check_victoire(turn, position):
        game_state = "win"
        winner = turn
      if coups == 9 and game_state != "win":
        game_state = "draw"
      if game_state == "running":
        turn = "X"

      continue

    choice = input("Tour de " + (player_x if turn == "X" else player_o) + " (" + turn + ") - Choisir une case (1-9) ou Q pour quitter : ")
    choice = choice.lstrip().rstrip()

    if choice.lower() == "q":
      if input("Voulez-vous quitter ? (Y/N) : ").lower() == "y":
        end_game()
        return
      continue

    if not choice.isdigit() or int(choice) < 1 or int(choice) > 9:
      print("\n[ERREUR] Position invalide !")
      time.sleep(1.5)
      continue

    position = int(choice) - 1

    if grid[position] in ["X", "O"]:
      print("\n[ERREUR] Cette case est déjà occupée !")
      time.sleep(1.5)
      continue

    print("\n[INFO] Le joueur "+turn+" a choisi la case "+choice+".")
    time.sleep(1)
 
    grid[position] = turn

    coups += 1

    if check_victoire(turn, position):
      game_state = "win"
      winner = turn

    if coups == 9 and game_state != "win":
      game_state = "draw"

    if game_state == "running":
      turn = "O" if turn == "X" else "X"

start_game()