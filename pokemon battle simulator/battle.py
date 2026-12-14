from random import randint, choice
from pokemon import *
from moves import *
from time import sleep


def battle():
    global player_pokemon, opposing_pokemon
    player_pokemon = leavanny
    opposing_pokemon = turtonator
    print("Battle Start!")
    sleep(0.5)
    print()
    attack_loop()

def attack_loop():
    global move_choice, true_move
    while player_pokemon["hp"] > 0 or opposing_pokemon["hp"] > 0:
        move_check = False
        print(f"Player {player_pokemon["species"]}'s HP: {player_pokemon["hp"]}")
        print(f"Opposing {opposing_pokemon["species"]}'s HP: {opposing_pokemon["hp"]}")
        sleep(0.5)
        print()
        print(f"What will {player_pokemon["species"]} do?")
        print()
        print(f"{player_pokemon["move1"]}\n{player_pokemon["move2"]}\n{player_pokemon["move3"]}\n{player_pokemon["move4"]}")
        print()
        move_choice = input("")
        true_move = move_list.get(move_choice)
        while move_check == False:
            if move_choice in player_pokemon["move1"] or move_choice in player_pokemon["move2"] or move_choice in player_pokemon["move3"] or move_choice in player_pokemon["move4"]:
                move_check = True
                player_attack()
            else: 
                move_choice = input("Invalid move choice. Please choose another move: ")
        opposing_attack()
        sleep(1)
        if player_pokemon["hp"] <= 0:
            print(f'{player_pokemon["species"]} fainted!')
            print("Computer wins!")
        if opposing_pokemon["hp"] <= 0:
            print(f'{opposing_pokemon["species"]} fainted!')
            print("Player wins!")
            

def player_attack():
    if true_move["category"] == "physical":
        damage = int((22 * true_move["power"] * (player_pokemon["atk"] / opposing_pokemon["def"])) // 50 + 2)
    if true_move["category"] == "special":
        damage = int((22 * true_move["power"] * (player_pokemon["sp_atk"] / opposing_pokemon["sp_def"])) / 50 + 2)
    sleep(1)
    print()
    print(f'{player_pokemon["species"]} used {move_choice}!')
    sleep(1)
    print(f'It dealt {damage} damage!')
    opposing_pokemon["hp"] -= damage

def opposing_attack():
    opposing_move = choice([opposing_pokemon["move1"], opposing_pokemon["move2"], opposing_pokemon["move3"], opposing_pokemon["move4"]])
    true_opposing_move = move_list.get(opposing_move)
    if true_opposing_move["category"] == "physical":
        damage = int((22 * true_opposing_move["power"] * (opposing_pokemon["atk"] / player_pokemon["def"])) // 50 + 2)
    if true_opposing_move["category"] == "special":
        damage = int((22 * true_opposing_move["power"] * (opposing_pokemon["sp_atk"] / player_pokemon["sp_def"])) / 50 + 2)
    sleep(1)
    print()
    print(f'{opposing_pokemon["species"]} used {opposing_move}!')
    sleep(1)
    print(f'It dealt {damage} damage!')
    print()
    player_pokemon["hp"] -= damage


battle()