import random

emojis = {'r': '🪨', 'p': '📃', 's': '✂️'}
choices = ('r', 's', 'p')

def get_user_choices():
    while True:
        user_choice = input('Enter your choice (r, s, p): ').lower()
        if user_choice in choices:
            return user_choice
        else:
            print('Invalid choice!')

def display_choices(user_choice, computer_choice):
    print(f'You chose {emojis[user_choice]}')
    print(f'Computer chose {emojis[computer_choice]}')

def determine_winner(user_choice, computer_choice):
    if computer_choice == user_choice:
        print('Tie!')
    elif ((user_choice == 'r' and computer_choice == 's') or
          (user_choice == 's' and computer_choice == 'p') or
          (user_choice == 'p' and computer_choice == 'r')):
        print('You win!')
    else:
        print('Computer wins!')

def play_game():
    while True:
        user_choice = get_user_choices()
        computer_choice = random.choice(choices)
        display_choices(user_choice, computer_choice)
        determine_winner(user_choice, computer_choice)

        continue_game = input('Want to continue? (y/n): ').lower()
        if continue_game == 'n':
            break

play_game()
