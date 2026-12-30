questions = [
    {
        "question": "Who is the best football player?",
        "options" : ["A) Messi", "B) Ronaldo", "C) Neymar", "D) Mbappe"],
        "answer"  : "B"
    },
    {
        "question": "What is the best car in the world?",
        "options" : ["A) Benz", "B) Porsche", "C) BMW", "D) Bugatti"],
        "answer"  : "D"
    },
    {
        "question": "What is the most popular country in the world?",
        "options" : ["A) Iran", "B) United States", "C) United Kingdom", "D) Germany"],
        "answer"  : "B"
    }
]

def get_valid_choices(options):
    valid_choices = [
        option.split(")", 1)[0].strip().upper()
        for option in options
    ]
    return valid_choices


def check_answer(user_answer, correct_answer):
    return user_answer == correct_answer


def calculate_points(is_correct):
    if is_correct:
        return 10
    return -2


players = {
    "Player 1": {
        "score": 0,
        "correct": 0,
        "incorrect": 0,
    },
    "Player 2": {
        "score": 0,
        "correct": 0,
        "incorrect": 0,
    },
}


while True:
    score = 0
    correct_answers = 0
    incorrect_answers = 0

    for question in questions:
        print(question["question"])
        for option in question["options"]:
            print(option)

        valid_choices = get_valid_choices(question["options"])

        while True:
            user_answer = input(f"Please enter one of {', '.join(valid_choices)}: ").strip().upper()
            if user_answer in valid_choices:
                break
            print(f"Invalid choice. Please choose {', '.join(valid_choices)}.")

        is_correct = check_answer(user_answer, question["answer"])
        points_earned = calculate_points(is_correct)

        if is_correct:
            score += points_earned
            correct_answers += 1
            print(f"Correct! Points earned: {points_earned}")
        else:
            score += points_earned
            incorrect_answers += 1
            print(f"Incorrect! Points earned: {points_earned}")

        print(f"Current total score: {score}")

    maximum_score = len(questions) * 10
    print("\nFinal summary:")
    print(f"Total score: {score}")
    print(f"Maximum possible score: {maximum_score}")
    print(f"Correct answers: {correct_answers}")
    print(f"Incorrect answers: {incorrect_answers}")

    while True:
        play_again = input("Would you like to play again? (Y/N): ").strip().upper()
        if play_again in ("Y", "N"):
            break
        print("Invalid response. Please enter Y or N.")

    if play_again == "N":
        print("Goodbye!")
        break
