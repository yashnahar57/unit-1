print("Welcome to the Python Pioneer Quiz!")
name = input("Enter your name: ").strip().title()
print("Hello,", name)
print("Answer each question by typing A, B, C or D.")

questions = [
    "Who created Python?",
    "In which year was Python first released?",
    "Which of these is a feature of Python?",
    "Which symbol is used for a single line comment?",
    "Which function is used to show output on screen?",
]

options = [
    ["A. Dennis Ritchie", "B. Guido van Rossum", "C. James Gosling", "D. Bjarne Stroustrup"],
    ["A. 1989", "B. 1991", "C. 1995", "D. 2000"],
    ["A. Easy to read", "B. Needs semicolons", "C. Only runs on Windows", "D. Not open source"],
    ["A. //", "B. /*", "C. #", "D. --"],
    ["A. echo()", "B. show()", "C. display()", "D. print()"],
]

answers = ["B", "B", "A", "C", "D"]
answer_text = [
    "B. Guido van Rossum",
    "B. 1991",
    "A. Easy to read",
    "C. #",
    "D. print()",
]

playing = True

while playing:
    score = 0

    for i in range(len(questions)):
        print()
        print("Question", i + 1, ":", questions[i])
        for option in options[i]:
            print(option)

        user_answer = input("Your answer: ").strip().upper()

        while user_answer not in ["A", "B", "C", "D"]:
            user_answer = input("Please type A, B, C or D: ").strip().upper()

        if user_answer == answers[i]:
            print("Correct!")
            score += 1
        elif user_answer != answers[i]:
            print("Incorrect. The right answer was", answer_text[i])
        else:
            print("Something went wrong.")

    print()
    print(name, "your final score is", score, "out of", len(questions))

    if score == 5:
        print("Excellent job!")
    elif score >= 3:
        print("Good effort!")
    else:
        print("You need more practice.")

    again = input("Would you like to play again? (yes/no): ").strip().lower()

    while again not in ["yes", "no"]:
        again = input("Please type yes or no: ").strip().lower()

    if again == "yes":
        score = 0
    else:
        playing = False
        print("Thanks for playing,", name)
