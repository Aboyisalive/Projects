import random

def generate_hint(secret_word, guess):
    hint = []
    for i in range(len(secret_word)):
        if guess[i] == secret_word[i]:
            hint.append(guess[i].upper())  # Correct letter, correct position
        elif guess[i] in secret_word:
            hint.append(guess[i].lower())  # Correct letter, wrong position
        else:
            hint.append('_')  # Letter not in the word
    return ' '.join(hint)

def play_game():
    secret_word = random.choice(["mosiah", "temple", "spirit", "gospel", "faith"])  # Set secret word
    attempts = 0
    print("Welcome to the word puzzle game!")
    print("Your hint is:", '_ ' * len(secret_word))
    
    while True:
        guess = input("Enter your guess: ").strip().lower()
        
        if len(guess) != len(secret_word):
            print(f"Your guess must have {len(secret_word)} letters.")
            continue
        
        attempts += 1
        
        if guess == secret_word:
            print(f"Congratulations! You guessed the word in {attempts} attempts.")
            break
        else:
            hint = generate_hint(secret_word, guess)
            print("Your hint is:", hint)

if __name__ == "__main__":
    play_game()
