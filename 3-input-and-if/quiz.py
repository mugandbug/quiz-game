name = input("What's your name? ")
score = 0

print("Welcome to the Big Hiss Quiz!")
answer = input("What is 7 x 8? ")

if answer == "56":
    print("Correct!")
    score += 1
elif answer == "54":
    print("So close! It's 56.")
else:
    print("Not quite. It's 56.")

print(f"{name}, your score is {score}")
