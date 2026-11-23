#  || Quiz Game ||


questions = [
    {
        "question": "What is the capital city of France?",
        "options": ["Berlin", "Paris", "Madrid"],
        "answer": 1,
    },
    {
        "question": "Which planet is known as the Red Planet?",
        "options": ["Mars", "Venus", "Jupiter"],
        "answer": 0,
    },
    {
        "question": "What is the chemical symbol for water?",
        "options": ["CO2", "O2", "H2O"],
        "answer": 2,
    },
    {
        "question": "How many continents are there on Earth?",
        "options": ["5", "7", "6"],
        "answer": 1,
    },
]


def play_quiz(questions):
    score = 0
    total = len(questions)
    question_number = 1

    for q in questions:
        print(f"\nQuestion {question_number}: {q['question']}")
        print(f"  1. {q['options'][0]}")
        print(f"  2. {q['options'][1]}")
        print(f"  3. {q['options'][2]}")

        while True:
            user_input = input("Your answer (1-3): ").strip()
            try:
                choice = int(user_input)
                if choice >= 1 and choice <= 3:
                    break
                else:
                    print("Invalid option! Please enter 1, 2, or 3.")
            except ValueError:
                print("Invalid input! Please enter a number.")

        if choice - 1 == q["answer"]:
            score += 1
            print("Correct!")
        else:
            correct_index = q["answer"]
            correct_text = q["options"][correct_index]
            print(f"Wrong! The answer was {correct_text}.")

        question_number += 1

    print(f"\nScore: {score} out of {total}")
    return score


def show_high_score(score):
    if score is None:
        print("\nNo games played yet! Play a quiz to set a high score.")
    else:
        print(f"\nHigh Score: {score}")


def add_question(questions):
    while True:
        new_question = input("\nEnter the question text: ").strip()
        if new_question != "":
            break
        print("Question text cannot be empty!")

    new_options = []
    option_number = 1

    while option_number <= 3:
        option = input(f"Enter option {option_number}: ").strip()
        if option != "":
            new_options.append(option)
            option_number += 1
        else:
            print("Option text cannot be empty!")

    while True:
        correct_input = input("Which option is correct? (1-3): ").strip()
        try:
            correct_choice = int(correct_input)
            if correct_choice >= 1 and correct_choice <= 3:
                break
            else:
                print("Invalid choice! Please enter 1, 2, or 3.")
        except ValueError:
            print("Invalid input! Please enter a number.")

    new_item = {
        "question": new_question,
        "options": new_options,
        "answer": correct_choice - 1,
    }
    questions.append(new_item)
    print("Question added successfully!")


high_score = None

while True:
    print("\n--- QUIZ MENU ---")
    print("1. Play quiz")
    print("2. Show high score")
    print("3. Add a question")
    print("4. Quit")

    choice = input("Choose an option (1-4): ").strip()

    if choice == "1":
        current_score = play_quiz(questions)
        if high_score is None or current_score > high_score:
            high_score = current_score
    elif choice == "2":
        show_high_score(high_score)
    elif choice == "3":
        add_question(questions)
    elif choice == "4":
        print("Thanks for playing! Goodbye.")
        break
    else:
        print("Invalid menu choice! Please enter 1, 2, 3, or 4.")