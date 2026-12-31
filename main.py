import tkinter as tk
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


BACKGROUND = "#101522"
CARD = "#1A2334"
CARD_ACTIVE = "#202D47"
SURFACE = "#252F43"
TEXT = "#F4F6FC"
MUTED = "#AAB5C8"
ACCENT = "#778BFA"
ACCENT_HOVER = "#6378EA"
CORRECT_COLOR = "#267A5B"
INCORRECT_COLOR = "#A6424D"


class QuizApp:
    def __init__(self, root, questions):
        self.root = root
        self.questions = questions
        self.players = {}
        self.player_names = []
        self.current_question_index = 0
        self.current_player_index = 0
        self.surrendered_by = None
        self.turn_start_time = 0.0
        self.timer_job = None
        self.transition_job = None
        self.answer_locked = False
        self.answer_buttons = {}
        self.score_labels = {}
        self.page = None

        self.root.title("2 Player Quiz Game")
        self.root.geometry("980x740")
        self.root.minsize(800, 640)
        self.root.configure(bg=BACKGROUND)
        self.root.protocol("WM_DELETE_WINDOW", self.exit_game)
        self.show_start_screen()

    def _new_page(self):
        if self.page is not None:
            self.page.destroy()
        self.page = tk.Frame(self.root, bg=BACKGROUND)
        self.page.pack(fill="both", expand=True)
        return self.page

    def _create_button(self, parent, text, command, background=ACCENT):
        return tk.Button(
            parent,
            text=text,
            command=command,
            bg=background,
            fg=TEXT,
            activebackground=ACCENT_HOVER,
            activeforeground=TEXT,
            disabledforeground=MUTED,
            relief="flat",
            bd=0,
            cursor="hand2",
            font=("Segoe UI", 11, "bold"),
            padx=18,
            pady=11,
        )

    def show_start_screen(self):
        page = self._new_page()
        card = tk.Frame(page, bg=CARD, padx=48, pady=38)
        card.place(relx=0.5, rely=0.5, anchor="center")

        tk.Label(
            card,
            text="2 Player Quiz Game",
            bg=CARD,
            fg=TEXT,
            font=("Segoe UI", 26, "bold"),
        ).pack(pady=(0, 8))
        tk.Label(
            card,
            text="Challenge a friend and see who knows the most.",
            bg=CARD,
            fg=MUTED,
            font=("Segoe UI", 11),
        ).pack(pady=(0, 28))

        self.name_entries = []
        for player_number in (1, 2):
            tk.Label(
                card,
                text=f"PLAYER {player_number} NAME",
                bg=CARD,
                fg=MUTED,
                font=("Segoe UI", 9, "bold"),
                anchor="w",
            ).pack(fill="x", pady=(8, 6))
            entry = tk.Entry(
                card,
                bg=SURFACE,
                fg=TEXT,
                insertbackground=TEXT,
                relief="flat",
                font=("Segoe UI", 12),
                width=34,
                highlightthickness=1,
                highlightbackground=SURFACE,
                highlightcolor=ACCENT,
            )
            entry.pack(fill="x", ipady=10)
            self.name_entries.append(entry)

        self.start_error = tk.Label(
            card,
            text="",
            bg=CARD,
            fg="#FF8585",
            font=("Segoe UI", 10),
            wraplength=350,
        )
        self.start_error.pack(pady=(12, 4))
        self._create_button(
            card, "Start Game", self.start_game
        ).pack(fill="x", pady=(8, 0))
        self.name_entries[0].focus_set()

    def start_game(self):
        names = [entry.get().strip() for entry in self.name_entries]
        if any(not name for name in names):
            self.start_error.configure(text="Enter a name for both players to continue.")
            return
        if names[0].casefold() == names[1].casefold():
            self.start_error.configure(text="Please enter a different name for each player.")
            return

        self.player_names = names
        self.players = {
            name: {"score": 0, "correct": 0, "incorrect": 0}
            for name in names
        }
        self.current_question_index = 0
        self.current_player_index = 0
        self.surrendered_by = None
        self.show_game_screen()

    def show_game_screen(self):
        self._stop_timer()
        self.answer_locked = False
        self.answer_buttons = {}
        self.score_labels = {}
        page = self._new_page()
        content = tk.Frame(page, bg=BACKGROUND)
        content.pack(fill="both", expand=True, padx=38, pady=24)

        question_number = self.current_question_index + 1
        tk.Label(
            content,
            text=f"QUESTION {question_number:02d} / {len(self.questions):02d}",
            bg=BACKGROUND,
            fg=MUTED,
            font=("Segoe UI", 10, "bold"),
        ).pack(anchor="w", pady=(0, 12))

        score_row = tk.Frame(content, bg=BACKGROUND)
        score_row.pack(fill="x", pady=(0, 18))
        current_player = self.player_names[self.current_player_index]
        for index, player_name in enumerate(self.player_names):
            score_card = tk.Frame(
                score_row,
                bg=CARD_ACTIVE if player_name == current_player else CARD,
                padx=18,
                pady=12,
                highlightthickness=1,
                highlightbackground=ACCENT if player_name == current_player else CARD,
            )
            score_card.pack(
                side="left" if index == 0 else "right",
                fill="x",
                expand=True,
                padx=(0, 8) if index == 0 else (8, 0),
            )
            tk.Label(
                score_card,
                text=player_name,
                bg=score_card["bg"],
                fg=TEXT,
                font=("Segoe UI", 11, "bold"),
            ).pack(side="left")
            score_label = tk.Label(
                score_card,
                text=f"{self.players[player_name]['score']} pts",
                bg=score_card["bg"],
                fg=TEXT,
                font=("Segoe UI", 15, "bold"),
            )
            score_label.pack(side="right")
            self.score_labels[player_name] = score_label

        question_card = tk.Frame(content, bg=CARD, padx=24, pady=18)
        question_card.pack(fill="x")
        question_top = tk.Frame(question_card, bg=CARD)
        question_top.pack(fill="x")
        tk.Label(
            question_top,
            text=f"{current_player}'s turn",
            bg=CARD,
            fg=ACCENT,
            font=("Segoe UI", 12, "bold"),
        ).pack(side="left")
        self.timer_label = tk.Label(
            question_top,
            text="0.0 s",
            bg=CARD,
            fg=TEXT,
            font=("Segoe UI", 15, "bold"),
        )
        self.timer_label.pack(side="right")
        tk.Label(
            question_card,
            text=self.questions[self.current_question_index]["question"],
            bg=CARD,
            fg=TEXT,
            font=("Segoe UI", 19, "bold"),
            justify="left",
            wraplength=760,
            anchor="w",
        ).pack(fill="x", pady=(16, 0))

        answers_frame = tk.Frame(content, bg=BACKGROUND)
        answers_frame.pack(fill="x", pady=(16, 8))
        answers_frame.grid_columnconfigure(0, weight=1)
        answers_frame.grid_columnconfigure(1, weight=1)
        question = self.questions[self.current_question_index]
        valid_choices = get_valid_choices(question["options"])
        for index, choice in enumerate(valid_choices):
            option_text = question["options"][index].split(")", 1)[1].strip()
            button = tk.Button(
                answers_frame,
                text=f"{choice}     {option_text}",
                command=lambda selected=choice: self.submit_answer(selected),
                bg=SURFACE,
                fg=TEXT,
                activebackground=ACCENT_HOVER,
                activeforeground=TEXT,
                disabledforeground=TEXT,
                relief="flat",
                bd=0,
                cursor="hand2",
                font=("Segoe UI", 12, "bold"),
                anchor="w",
                padx=20,
                pady=14,
            )
            button.grid(
                row=index // 2,
                column=index % 2,
                sticky="ew",
                padx=6,
                pady=6,
            )
            self.answer_buttons[choice] = button

        self.feedback_label = tk.Label(
            content,
            text="Choose an answer to score points.",
            bg=BACKGROUND,
            fg=MUTED,
            font=("Segoe UI", 10),
        )
        self.feedback_label.pack(pady=(2, 8))
        self.surrender_button = self._create_button(
            content,
            "Surrender",
            self.surrender,
            background=INCORRECT_COLOR,
        )
        self.surrender_button.pack()

        self.turn_start_time = time.perf_counter()
        self._update_timer()

    def _update_timer(self):
        self.timer_job = None
        if self.answer_locked or not hasattr(self, "timer_label"):
            return
        elapsed = time.perf_counter() - self.turn_start_time
        self.timer_label.configure(text=f"{elapsed:.1f} s")
        self.timer_job = self.root.after(100, self._update_timer)

    def _stop_timer(self):
        if self.timer_job is not None:
            self.root.after_cancel(self.timer_job)
            self.timer_job = None

    def submit_answer(self, selected_answer):
        if self.answer_locked:
            return
        self.answer_locked = True
        response_time = time.perf_counter() - self.turn_start_time
        self._stop_timer()

        question = self.questions[self.current_question_index]
        player_name = self.player_names[self.current_player_index]
        player_stats = self.players[player_name]
        is_correct = check_answer(selected_answer, question["answer"])
        points_earned = calculate_points(is_correct)
        bonus_points = calculate_speed_bonus(is_correct, response_time)
        total_points_earned = points_earned + bonus_points
        update_player_stats(player_stats, is_correct, total_points_earned)

        for choice, button in self.answer_buttons.items():
            button.configure(state="disabled")
            if choice == question["answer"]:
                button.configure(bg=CORRECT_COLOR)
            elif choice == selected_answer:
                button.configure(bg=INCORRECT_COLOR)

        result = "Correct!" if is_correct else "Incorrect."
        self.feedback_label.configure(
            text=(
                f"{result} Base: {points_earned:+d}  |  "
                f"Speed bonus: +{bonus_points}  |  "
                f"Total: {total_points_earned:+d}"
            ),
            fg="#73D6A9" if is_correct else "#FF8585",
        )
        self.score_labels[player_name].configure(
            text=f"{player_stats['score']} pts"
        )
        self.surrender_button.configure(state="disabled")
        self.transition_job = self.root.after(1350, self.advance_turn)

    def advance_turn(self):
        self.transition_job = None
        if self.current_player_index == 0:
            self.current_player_index = 1
        else:
            self.current_player_index = 0
            self.current_question_index += 1

        if self.current_question_index >= len(self.questions):
            self.show_results()
            return
        self.show_game_screen()

    def surrender(self):
        if self.answer_locked:
            return
        self.answer_locked = True
        self.surrendered_by = self.player_names[self.current_player_index]
        self._stop_timer()
        self.show_results(self.surrendered_by)

    def show_results(self, surrendered_by=None):
        self._stop_timer()
        self.answer_locked = True
        page = self._new_page()
        content = tk.Frame(page, bg=BACKGROUND)
        content.pack(fill="both", expand=True, padx=42, pady=28)

        tk.Label(
            content,
            text="Game Results",
            bg=BACKGROUND,
            fg=TEXT,
            font=("Segoe UI", 25, "bold"),
        ).pack(pady=(0, 8))
        winner = get_winner(self.players, surrendered_by)
        if surrendered_by is not None:
            result_message = f"{winner} wins! {surrendered_by} surrendered."
        elif winner is None:
            result_message = "The game is a draw!"
        else:
            result_message = f"{winner} wins!"
        tk.Label(
            content,
            text=result_message,
            bg=BACKGROUND,
            fg=ACCENT,
            font=("Segoe UI", 15, "bold"),
        ).pack(pady=(0, 20))

        summaries = get_player_summaries(
            self.players, maximum_score=len(self.questions) * 15
        )
        summary_row = tk.Frame(content, bg=BACKGROUND)
        summary_row.pack(fill="x", pady=(0, 16))
        for index, summary in enumerate(summaries):
            summary_card = tk.Frame(
                summary_row,
                bg=CARD,
                padx=22,
                pady=20,
                highlightthickness=1,
                highlightbackground=SURFACE,
            )
            summary_card.pack(
                side="left" if index == 0 else "right",
                fill="both",
                expand=True,
                padx=(0, 8) if index == 0 else (8, 0),
            )
            tk.Label(
                summary_card,
                text=summary["player_name"],
                bg=CARD,
                fg=TEXT,
                font=("Segoe UI", 12, "bold"),
            ).pack(anchor="w")
            tk.Label(
                summary_card,
                text=f"{summary['score']} points",
                bg=CARD,
                fg=ACCENT,
                font=("Segoe UI", 23, "bold"),
            ).pack(anchor="w", pady=(8, 12))
            tk.Label(
                summary_card,
                text=f"Correct answers: {summary['correct']}",
                bg=CARD,
                fg=MUTED,
                font=("Segoe UI", 10),
            ).pack(anchor="w", pady=2)
            tk.Label(
                summary_card,
                text=f"Incorrect answers: {summary['incorrect']}",
                bg=CARD,
                fg=MUTED,
                font=("Segoe UI", 10),
            ).pack(anchor="w", pady=2)
        tk.Label(
            content,
            text=f"Maximum possible score: {len(self.questions) * 15}",
            bg=BACKGROUND,
            fg=MUTED,
            font=("Segoe UI", 10),
        ).pack(pady=(0, 20))

        button_row = tk.Frame(content, bg=BACKGROUND)
        button_row.pack()
        self._create_button(
            button_row, "Play Again", self.play_again
        ).pack(side="left", padx=8)
        self._create_button(
            button_row, "Exit", self.exit_game, background=SURFACE
        ).pack(side="left", padx=8)

    def play_again(self):
        self._stop_timer()
        if self.transition_job is not None:
            self.root.after_cancel(self.transition_job)
            self.transition_job = None
        reset_player_stats(self.players)
        self.current_question_index = 0
        self.current_player_index = 0
        self.surrendered_by = None
        self.answer_locked = False
        self.show_game_screen()

    def exit_game(self):
        self._stop_timer()
        if self.transition_job is not None:
            self.root.after_cancel(self.transition_job)
            self.transition_job = None
        self.root.destroy()


def main():
    root = tk.Tk()
    QuizApp(root, questions)
    root.mainloop()


if __name__ == "__main__":
    main()
