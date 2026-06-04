import random
import tkinter as tk
from tkinter import messagebox

# Game Constants
COLOR_BG = "#0c0c16"          # Deep cosmic black/indigo
COLOR_CARD = "#16162a"        # Deep navy/indigo card background
COLOR_TEXT_PRIMARY = "#ffffff"# White text
COLOR_TEXT_MUTED = "#8e8ea8"  # Slate grey text
COLOR_ACCENT = "#3a86f0"      # Accent blue

# Winner colors
COLOR_WIN = "#2e7d32"         # Deep forest green
COLOR_LOSE = "#c62828"        # Deep crimson red
COLOR_TIE = "#ef6c00"         # Warm amber orange

CHOICES = {
    "Rock": {"emoji": "🪨", "beats": "Scissors"},
    "Paper": {"emoji": "📄", "beats": "Rock"},
    "Scissors": {"emoji": "✂️", "beats": "Paper"}
}

# Neon-themed styles for each move
BUTTON_STYLES = {
    "Rock": {
        "bg": "#2a1e12",
        "active_bg": "#3d2a18",
        "accent": "#ff9800",
        "fg": "#ffe0b2"
    },
    "Paper": {
        "bg": "#0f262a",
        "active_bg": "#15383f",
        "accent": "#00e5ff",
        "fg": "#e0f7fa"
    },
    "Scissors": {
        "bg": "#2a1222",
        "active_bg": "#3d1831",
        "accent": "#ff2a6d",
        "fg": "#ffe0e9"
    }
}

class RockPaperScissorsGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Rock Paper Scissors")
        self.root.geometry("520x650")
        self.root.configure(bg=COLOR_BG)
        
        # Start in fullscreen mode
        self.root.attributes("-fullscreen", True)
        
        # Bind keys for fullscreen toggling
        self.root.bind("<F11>", self.toggle_fullscreen)
        self.root.bind("<Escape>", self.exit_fullscreen)

        # Game State
        self.player_score = 0
        self.computer_score = 0
        self.rounds_played = 0

        # Build UI
        self.create_widgets()

    def toggle_fullscreen(self, event=None):
        is_fullscreen = self.root.attributes("-fullscreen")
        self.root.attributes("-fullscreen", not is_fullscreen)
        if is_fullscreen:
            self.root.geometry("520x650")

    def exit_fullscreen(self, event=None):
        self.root.attributes("-fullscreen", False)
        self.root.geometry("520x650")

    def create_widgets(self):
        # Container to center all content on any resolution
        container = tk.Frame(self.root, bg=COLOR_BG)
        container.pack(expand=True)

        # 1. Header Frame (Vibrant Multi-colored Title)
        header_frame = tk.Frame(container, bg=COLOR_BG)
        header_frame.pack(fill="x", pady=(30, 10))

        title_inner_frame = tk.Frame(header_frame, bg=COLOR_BG)
        title_inner_frame.pack()

        lbl_rock = tk.Label(title_inner_frame, text="ROCK", font=("Helvetica", 20, "bold"), fg="#ff9800", bg=COLOR_BG)
        lbl_rock.pack(side="left")

        lbl_dot1 = tk.Label(title_inner_frame, text="  •  ", font=("Helvetica", 20, "bold"), fg=COLOR_TEXT_MUTED, bg=COLOR_BG)
        lbl_dot1.pack(side="left")

        lbl_paper = tk.Label(title_inner_frame, text="PAPER", font=("Helvetica", 20, "bold"), fg="#00e5ff", bg=COLOR_BG)
        lbl_paper.pack(side="left")

        lbl_dot2 = tk.Label(title_inner_frame, text="  •  ", font=("Helvetica", 20, "bold"), fg=COLOR_TEXT_MUTED, bg=COLOR_BG)
        lbl_dot2.pack(side="left")

        lbl_scissors = tk.Label(title_inner_frame, text="SCISSORS", font=("Helvetica", 20, "bold"), fg="#ff2a6d", bg=COLOR_BG)
        lbl_scissors.pack(side="left")

        subtitle_label = tk.Label(
            header_frame,
            text="First to 10 points wins! (F11: Toggle Screen | Esc: Exit Fullscreen)",
            font=("Helvetica", 10),
            fg=COLOR_TEXT_MUTED,
            bg=COLOR_BG
        )
        subtitle_label.pack(pady=(5, 0))

        # 2. Scoreboard Frame (Two Neon outline side-by-side cards)
        score_frame = tk.Frame(container, bg=COLOR_BG)
        score_frame.pack(fill="x", padx=40, pady=15)

        # Player Score Card
        self.player_score_frame = tk.Frame(score_frame, bg="#0f2038", bd=1, highlightbackground="#3a86f0", highlightthickness=1)
        self.player_score_frame.grid(row=0, column=0, padx=(0, 10), sticky="nsew")

        player_title = tk.Label(
            self.player_score_frame,
            text="PLAYER",
            font=("Helvetica", 10, "bold"),
            fg="#89b4fa",
            bg="#0f2038"
        )
        player_title.pack(pady=(10, 2))

        self.player_score_val = tk.Label(
            self.player_score_frame,
            text="0",
            font=("Helvetica", 32, "bold"),
            fg=COLOR_TEXT_PRIMARY,
            bg="#0f2038"
        )
        self.player_score_val.pack(pady=(0, 10))

        # VS separator
        vs_score_lbl = tk.Label(
            score_frame,
            text=":",
            font=("Helvetica", 24, "bold"),
            fg=COLOR_TEXT_MUTED,
            bg=COLOR_BG
        )
        vs_score_lbl.grid(row=0, column=1, padx=5)

        # Computer Score Card
        self.computer_score_frame = tk.Frame(score_frame, bg="#2c121e", bd=1, highlightbackground="#ff2a6d", highlightthickness=1)
        self.computer_score_frame.grid(row=0, column=2, padx=(10, 0), sticky="nsew")

        computer_title = tk.Label(
            self.computer_score_frame,
            text="COMPUTER",
            font=("Helvetica", 10, "bold"),
            fg="#ff2a6d",
            bg="#2c121e"
        )
        computer_title.pack(pady=(10, 2))

        self.computer_score_val = tk.Label(
            self.computer_score_frame,
            text="0",
            font=("Helvetica", 32, "bold"),
            fg=COLOR_TEXT_PRIMARY,
            bg="#2c121e"
        )
        self.computer_score_val.pack(pady=(0, 10))

        score_frame.grid_columnconfigure(0, weight=1)
        score_frame.grid_columnconfigure(1, weight=0)
        score_frame.grid_columnconfigure(2, weight=1)

        # 3. Game Play / Arena Area (Where choices are displayed)
        arena_frame = tk.Frame(container, bg=COLOR_BG)
        arena_frame.pack(fill="x", padx=40, pady=10)

        # Player Choice Display Card
        self.player_choice_frame = tk.Frame(arena_frame, bg=COLOR_CARD, width=130, height=130, bd=1, highlightbackground="#22223c", highlightthickness=1)
        self.player_choice_frame.pack_propagate(False)
        self.player_choice_frame.grid(row=0, column=0, pady=10)

        self.player_emoji_lbl = tk.Label(
            self.player_choice_frame,
            text="❓",
            font=("Segoe UI Emoji", 48),
            bg=COLOR_CARD
        )
        self.player_emoji_lbl.place(relx=0.5, rely=0.45, anchor="center")
        
        self.player_lbl = tk.Label(
            self.player_choice_frame,
            text="You",
            font=("Helvetica", 10, "bold"),
            fg=COLOR_TEXT_MUTED,
            bg=COLOR_CARD
        )
        self.player_lbl.place(relx=0.5, rely=0.85, anchor="center")

        # VS indicator in Arena
        vs_lbl = tk.Label(
            arena_frame,
            text="VS",
            font=("Helvetica", 14, "bold italic"),
            fg=COLOR_TEXT_MUTED,
            bg=COLOR_BG
        )
        vs_lbl.grid(row=0, column=1, padx=20)

        # Computer Choice Display Card
        self.computer_choice_frame = tk.Frame(arena_frame, bg=COLOR_CARD, width=130, height=130, bd=1, highlightbackground="#22223c", highlightthickness=1)
        self.computer_choice_frame.pack_propagate(False)
        self.computer_choice_frame.grid(row=0, column=2, pady=10)

        self.computer_emoji_lbl = tk.Label(
            self.computer_choice_frame,
            text="❓",
            font=("Segoe UI Emoji", 48),
            bg=COLOR_CARD
        )
        self.computer_emoji_lbl.place(relx=0.5, rely=0.45, anchor="center")

        self.computer_lbl = tk.Label(
            self.computer_choice_frame,
            text="CPU",
            font=("Helvetica", 10, "bold"),
            fg=COLOR_TEXT_MUTED,
            bg=COLOR_CARD
        )
        self.computer_lbl.place(relx=0.5, rely=0.85, anchor="center")

        arena_frame.grid_columnconfigure(0, weight=1)
        arena_frame.grid_columnconfigure(1, weight=0)
        arena_frame.grid_columnconfigure(2, weight=1)

        # 4. Result/Status Banner
        self.result_lbl = tk.Label(
            container,
            text="Choose your move to begin!",
            font=("Helvetica", 12, "bold"),
            fg=COLOR_TEXT_PRIMARY,
            bg=COLOR_BG,
            pady=10
        )
        self.result_lbl.pack(fill="x", padx=40, pady=(15, 20))

        # 5. Player Controls Frame (Action Buttons)
        controls_frame = tk.Frame(container, bg=COLOR_BG)
        controls_frame.pack(fill="x", padx=40, pady=(0, 10))

        # Rock Button
        self.rock_btn = self.create_choice_button(
            controls_frame, "Rock", CHOICES["Rock"]["emoji"], 0
        )
        # Paper Button
        self.paper_btn = self.create_choice_button(
            controls_frame, "Paper", CHOICES["Paper"]["emoji"], 1
        )
        # Scissors Button
        self.scissors_btn = self.create_choice_button(
            controls_frame, "Scissors", CHOICES["Scissors"]["emoji"], 2
        )

        controls_frame.grid_columnconfigure(0, weight=1)
        controls_frame.grid_columnconfigure(1, weight=1)
        controls_frame.grid_columnconfigure(2, weight=1)

        # 6. Bottom Options (Reset and Score Control)
        bottom_frame = tk.Frame(container, bg=COLOR_BG)
        bottom_frame.pack(fill="x", padx=40, pady=(30, 0))

        reset_btn = tk.Button(
            bottom_frame,
            text="Reset Scores",
            font=("Helvetica", 10, "bold"),
            fg=COLOR_TEXT_MUTED,
            bg=COLOR_BG,
            activeforeground=COLOR_TEXT_PRIMARY,
            activebackground=COLOR_BG,
            bd=0,
            cursor="hand2",
            command=self.reset_game
        )
        reset_btn.pack(side="left", pady=5)
        reset_btn.bind("<Enter>", lambda e: reset_btn.configure(fg=COLOR_TEXT_PRIMARY))
        reset_btn.bind("<Leave>", lambda e: reset_btn.configure(fg=COLOR_TEXT_MUTED))

        round_counter_lbl = tk.Label(
            bottom_frame,
            text=f"Rounds: {self.rounds_played}",
            font=("Helvetica", 10),
            fg=COLOR_TEXT_MUTED,
            bg=COLOR_BG
        )
        round_counter_lbl.pack(side="right", pady=5)
        self.round_counter_lbl = round_counter_lbl

    def create_choice_button(self, parent, name, emoji, col):
        style = BUTTON_STYLES[name]
        # Styled frame with default border color
        btn_frame = tk.Frame(parent, bg=style["bg"], bd=1, highlightbackground="#22223c", highlightthickness=1)
        btn_frame.grid(row=0, column=col, padx=8)

        btn = tk.Button(
            btn_frame,
            text=f"{emoji}\n\n{name.upper()}",
            font=("Helvetica", 10, "bold"),
            fg=style["fg"],
            bg=style["bg"],
            activeforeground=style["fg"],
            activebackground=style["active_bg"],
            bd=0,
            width=10,
            height=5,
            cursor="hand2",
            command=lambda: self.play_round(name)
        )
        btn.pack(padx=2, pady=2)

        # Dynamic hover colors
        def on_enter(e):
            btn_frame.configure(highlightbackground=style["accent"])
            btn.configure(bg=style["active_bg"])

        def on_leave(e):
            btn_frame.configure(highlightbackground="#22223c")
            btn.configure(bg=style["bg"])

        btn.bind("<Enter>", on_enter)
        btn.bind("<Leave>", on_leave)
        
        return btn

    def play_round(self, player_choice):
        computer_choice = random.choice(list(CHOICES.keys()))

        p_style = BUTTON_STYLES[player_choice]
        c_style = BUTTON_STYLES[computer_choice]

        # Update Visual Arena Cards with move-specific colors and borders
        self.player_choice_frame.configure(bg=p_style["bg"], highlightbackground=p_style["accent"])
        self.player_emoji_lbl.configure(text=CHOICES[player_choice]["emoji"], bg=p_style["bg"])
        self.player_lbl.configure(bg=p_style["bg"], fg=p_style["fg"])

        self.computer_choice_frame.configure(bg=c_style["bg"], highlightbackground=c_style["accent"])
        self.computer_emoji_lbl.configure(text=CHOICES[computer_choice]["emoji"], bg=c_style["bg"])
        self.computer_lbl.configure(bg=c_style["bg"], fg=c_style["fg"])

        # Determine Winner
        if player_choice == computer_choice:
            result_text = f"Both chose {player_choice}. It's a Tie! 🤝"
            result_color = COLOR_TIE
            outcome = "tie"
        elif CHOICES[player_choice]["beats"] == computer_choice:
            result_text = f"Your {player_choice} beats CPU's {computer_choice}. You Win! 🎉"
            result_color = COLOR_WIN
            self.player_score += 1
            outcome = "win"
        else:
            result_text = f"CPU's {computer_choice} beats your {player_choice}. CPU Wins! 😢"
            result_color = COLOR_LOSE
            self.computer_score += 1
            outcome = "lose"

        # Update scores and rounds
        self.rounds_played += 1
        self.player_score_val.configure(text=str(self.player_score))
        self.computer_score_val.configure(text=str(self.computer_score))
        self.round_counter_lbl.configure(text=f"Rounds: {self.rounds_played}")

        # Update result label with styling
        self.result_lbl.configure(
            text=result_text,
            fg=COLOR_TEXT_PRIMARY,
            bg=result_color
        )

        # Highlight winner/loser cards
        self.flash_borders(outcome, p_style["accent"], c_style["accent"])

        # Check for Game Over condition (First to 10)
        if self.player_score >= 10:
            self.end_game("Congratulations! You won the match! 🏆")
        elif self.computer_score >= 10:
            self.end_game("Game Over! The Computer won the match. 🤖")

    def flash_borders(self, outcome, p_accent, c_accent):
        # We emphasize the winner with a thicker border flash
        if outcome == "win":
            self.player_choice_frame.configure(highlightbackground=COLOR_WIN, highlightthickness=2)
            self.computer_choice_frame.configure(highlightbackground="#22223c", highlightthickness=1)
        elif outcome == "lose":
            self.player_choice_frame.configure(highlightbackground="#22223c", highlightthickness=1)
            self.computer_choice_frame.configure(highlightbackground=COLOR_LOSE, highlightthickness=2)
        else:
            self.player_choice_frame.configure(highlightbackground=COLOR_TIE, highlightthickness=2)
            self.computer_choice_frame.configure(highlightbackground=COLOR_TIE, highlightthickness=2)

    def end_game(self, message):
        # Prompt player to play again
        play_again = messagebox.askyesno("Match Finished", f"{message}\n\nDo you want to play another match?")
        if play_again:
            self.reset_game()
        else:
            self.root.quit()

    def reset_game(self):
        self.player_score = 0
        self.computer_score = 0
        self.rounds_played = 0
        self.player_score_val.configure(text="0")
        self.computer_score_val.configure(text="0")
        self.round_counter_lbl.configure(text="Rounds: 0")
        
        # Reset Arena Cards to default neutral gray
        self.player_emoji_lbl.configure(text="❓", bg=COLOR_CARD)
        self.player_lbl.configure(bg=COLOR_CARD, fg=COLOR_TEXT_MUTED)
        self.player_choice_frame.configure(bg=COLOR_CARD, highlightbackground="#22223c", highlightthickness=1)
        
        self.computer_emoji_lbl.configure(text="❓", bg=COLOR_CARD)
        self.computer_lbl.configure(bg=COLOR_CARD, fg=COLOR_TEXT_MUTED)
        self.computer_choice_frame.configure(bg=COLOR_CARD, highlightbackground="#22223c", highlightthickness=1)
        
        self.result_lbl.configure(
            text="Choose your move to begin!",
            bg=COLOR_BG,
            fg=COLOR_TEXT_PRIMARY
        )


if __name__ == "__main__":
    root = tk.Tk()
    app = RockPaperScissorsGame(root)
    root.mainloop()
