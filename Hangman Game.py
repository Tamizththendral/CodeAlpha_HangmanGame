import random
words=["python","coding","laptop","gaming","science"]
word=random.choice(words)
guessed_letters=[]
wrong_guesses=0
max_guesses=6
print("HANGMAN GAME")
while wrong_guesses<max_guesses:
    display_word=""
    for letter in word:
        if letter in guessed_letters:
            display_word+=letter+" "
        else:
            display_word+="_ "
    print("\nWord:",display_word)
    if "_" not in display_word:
        print("Congratulations! You guessed the word correctly.")
        break
    guess=input("Enter a letter: ").lower()
    if guess in guessed_letters:
        print("You already guessed that letter.")
    elif guess in word:
        guessed_letters.append(guess)
        print("Correct guess")
    else:
        guessed_letters.append(guess)
        wrong_guesses+=1
        print("Wrong guess")
        print("Remaining attempts:",max_guesses-wrong_guesses)
if wrong_guesses==max_guesses:
    print("\nGame Over")
    print("The word was:",word)
