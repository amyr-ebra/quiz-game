import time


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


def calculate_speed_bonus(is_correct, response_time):
    if not is_correct:
        return 0
    if response_time < 3:
        return 5
    if response_time <= 5:
        return 3
    if response_time <= 8:
        return 1
    return 0


def update_player_stats(player_stats, is_correct, total_points_earned):
    player_stats["score"] += total_points_earned
    if is_correct:
        player_stats["correct"] += 1
    else:
        player_stats["incorrect"] += 1


def get_player_summaries(players, maximum_score):
    summaries = []
    for player_name, player_stats in players.items():
        summaries.append({
            "player_name": player_name,
            "score": player_stats["score"],
            "maximum_score": maximum_score,
            "correct": player_stats["correct"],
            "incorrect": player_stats["incorrect"],
        })
    return summaries


def get_winner(players, surrendered_by):
    player_names = list(players)
    if surrendered_by is not None:
        return next(name for name in player_names if name != surrendered_by)

    player_1, player_2 = player_names
    player_1_score = players[player_1]["score"]
    player_2_score = players[player_2]["score"]
    if player_1_score == player_2_score:
        return None
    if player_1_score > player_2_score:
        return player_1
    return player_2


def reset_player_stats(players):
    for player_stats in players.values():
        player_stats["score"] = 0
        player_stats["correct"] = 0
        player_stats["incorrect"] = 0


def play_game(questions, players):
    while True:
        surrendered_by = None

        for question in questions:
            for player_name, player_stats in players.items():
                turn_start_time = time.perf_counter()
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

                response_time = time.perf_counter() - turn_start_time
                is_correct = check_answer(user_answer, question["answer"])
                points_earned = calculate_points(is_correct)
                bonus_points = calculate_speed_bonus(is_correct, response_time)

                total_points_earned = points_earned + bonus_points
                update_player_stats(player_stats, is_correct, total_points_earned)

                if is_correct:
                    print("Correct!")
                else:
                    print("Incorrect!")

                print(f"Response time: {response_time:.2f} seconds")
                bonus_unit = "point" if bonus_points == 1 else "points"
                print(f"Speed bonus: {bonus_points} {bonus_unit}")
                print(f"Total points earned: {total_points_earned}")
                print(f"{player_name}'s current total score: {player_stats['score']}")

            if surrendered_by is not None:
                break

        maximum_score = len(questions) * 15
        print("\nFinal summaries:")
        player_summaries = get_player_summaries(players, maximum_score)
        for summary in player_summaries:
            print(f"\n{summary['player_name']}:")
            print(f"Total score: {summary['score']}")
            print(f"Maximum possible score: {summary['maximum_score']}")
            print(f"Correct answers: {summary['correct']}")
            print(f"Incorrect answers: {summary['incorrect']}")

        winner = get_winner(players, surrendered_by)
        if surrendered_by is not None:
            print(f"{winner} wins! {surrendered_by} surrendered.")
        elif winner is None:
            print("The game is a tie!")
        else:
            print(f"{winner} wins!")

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

        reset_player_stats(players)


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

play_game(questions, players)
