questions = [
    "What is 7 x 8?",
    "Which planet is biggest?",
    "How many legs on a spider?",
]
answers = ["56", "jupiter", "8"]

name = input("What's your name? ")
score = 0

print("Welcome to the Big Hiss Quiz!")
for question, answer in zip(questions, answers):
    reply = input(question + " ")
    if reply.strip().lower() == answer:
        print("Correct!")
        score += 1
    else:
        print(f"Not quite. It's {answer}.")

print(f"{name}, you scored {score} out of {len(questions)}")
