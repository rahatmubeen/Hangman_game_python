import random
from hangman_stages import stages
from hangman_words import word_list

art = """
██╗░░██╗░█████╗░███╗░░██╗░██████╗░███╗░░░███╗░█████╗░███╗░░██╗
██║░░██║██╔══██╗████╗░██║██╔════╝░████╗░████║██╔══██╗████╗░██║
███████║███████║██╔██╗██║██║░░██╗░██╔████╔██║███████║██╔██╗██║
██╔══██║██╔══██║██║╚████║██║░░╚██╗██║╚██╔╝██║██╔══██║██║╚████║
██║░░██║██║░░██║██║░╚███║╚██████╔╝██║░╚═╝░██║██║░░██║██║░╚███║
╚═╝░░╚═╝╚═╝░░╚═╝╚═╝░░╚══╝░╚═════╝░╚═╝░░░░░╚═╝╚═╝░░╚═╝╚═╝░░╚══╝
"""
print(art)

print("******************GUESS THE RIGHT WORD MOFO******************")

chosen_word=random.choice(word_list)

placeholder = ""

for count in range(len(chosen_word)):
    placeholder += "_"
print(placeholder)
game_over = False

player_lives = 0
correct_letters = []

while not game_over:

    print(stages[player_lives])
    display = ""
    guess=input("Guess a letter: ").lower()

    letter_exists = False
    for letter in chosen_word:
        if letter == guess:
            display += letter
            correct_letters.append(letter)
            letter_exists = True
        elif letter in correct_letters:
            display += letter
        else:
            display += "_"
        
    if not letter_exists:
        player_lives += 1
    

    print(display)
    

    if "_" not in display:
        game_over = True
        print("***************************You Win***************************")
    elif player_lives == 6:
        game_over = True
        print(stages[player_lives])
        print("***************************You lose***************************")