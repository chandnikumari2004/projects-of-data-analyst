import random

easy_words=['apple','train','tiger','money','India']
medium_words=['python','bottle','king','planet','laptop']
hard_words=['elephant','diamond','computer','mountain','umbrella']

print("Welcome to the password guessing game")
print("Choose a difficulty level: easy, medium or hard ")
level=input('Enter difficulty: ').lower()
if level=='easy':
    secret=random.choice(easy_words)
elif level=='medium':
    secret=random.choice(medium_words)
elif level=='hard':
    secret=random.choice(hard_words)
else:
    print("Invalid choice. Diffculty to easy level")
    secret=random.choice(easy_words)
attempts=0
print("\n  Guess the secret password")   
while True:
    guess=input("Enter your guess: ").lower()
    attempts +=1 
    if guess==secret:
        print(f"Congratulation! You guessed it in {attempts} attempts.")
        print("Game Over")
        break
    hint= ""
    for i in range(len(secret)):
        if i<len(guess) and guess[i]==secret[i]:
            hint+=guess[i]
        else:
            hint +="_"
    print("hint :", hint)
   
