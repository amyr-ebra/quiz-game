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
    surrendered_by = None

    for question in questions:
        for player_name, player_stats in players.items():
            print(f"\n{player_name}'s turn:")
            print(question["question"])
            for option in question["options"]:
                print(option)

            valid_choices = get_valid_choices(question["options"])

            while True:
                user_answer = input(
                    f"Please enter one of {', '.join(valid_choices)}, or S to surrender: "
                ).strip().upper()
                if user_answer == "S":
                    surrendered_by = player_name
                    break
                if user_answer in valid_choices:
                    break
                print(f"Invalid choice. Please choose {', '.join(valid_choices)}.")

            if surrendered_by is not None:
                break

            is_correct = check_answer(user_answer, question["answer"])
            points_earned = calculate_points(is_correct)
            player_stats["score"] += points_earned

            if is_correct:
                player_stats["correct"] += 1
                print(f"Correct! Points earned: {points_earned}")
            else:
                player_stats["incorrect"] += 1
                print(f"Incorrect! Points earned: {points_earned}")

            print(f"{player_name}'s current total score: {player_stats['score']}")

        if surrendered_by is not None:
            break

    maximum_score = len(questions) * 10
    print("\nFinal summaries:")
    for player_name, player_stats in players.items():
        print(f"\n{player_name}:")
        print(f"Total score: {player_stats['score']}")
        print(f"Maximum possible score: {maximum_score}")
        print(f"Correct answers: {player_stats['correct']}")
        print(f"Incorrect answers: {player_stats['incorrect']}")

    player_names = list(players)
    if surrendered_by is not None:
        winner = next(name for name in player_names if name != surrendered_by)
        print(f"{winner} wins! {surrendered_by} surrendered.")
    else:
        player_1_score = players[player_names[0]]["score"]
        player_2_score = players[player_names[1]]["score"]
        if player_1_score == player_2_score:
            print("The game is a tie!")
        elif player_1_score > player_2_score:
            print(f"{player_names[0]} wins!")
        else:
            print(f"{player_names[1]} wins!")

    if surrendered_by is not None:
        break

    while True:
        play_again = input("Would you like to play again? (Y/N): ").strip().upper()
        if play_again in ("Y", "N"):
            break
        print("Invalid response. Please enter Y or N.")

    if play_again == "N":
        print("Goodbye!")
        break

    for player_stats in players.values():
        player_stats["score"] = 0
        player_stats["correct"] = 0
        player_stats["incorrect"] = 0
