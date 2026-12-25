import random

quiz = [
    {"ask": "What is 7 x 8?", "answer": "56"},
    {"ask": "Which planet is biggest?", "answer": "Jupiter"},
    {"ask": "How many legs on a spider?", "answer": "8"},
]


def read_count():
    while True:
        typed = input("How many questions? ")
        try:
            count = int(typed)
            if 1 <= count <= len(quiz):
                return count
        except ValueError:
            pass  # Not a number, so ask again
        print(f"Please type 1 to {len(quiz)}.")


def ask(item):
    reply = input(item["ask"] + " ")
    if reply.strip().lower() == item["answer"].lower():
        print("Correct!")
        return 1
    print(f"Not quite. It's {item['answer']}.")
    return 0


def play():
    print("Welcome to the Big Hiss Quiz!")
    name = input("What's your name? ")
    count = read_count()
    score = 0
    for item in random.sample(quiz, count):
        score += ask(item)
    print(f"{name}, you scored {score} out of {count}")


play()
