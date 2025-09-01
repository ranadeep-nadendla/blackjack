from blackjack.deck import Deck
from blackjack.hand import Hand
try:
    import tkinter as tk
except ImportError:  # python 2
    import Tkinter as tk
# create main window


class BlackjackGame:
    def __init__(self, root):
        """
        Initialize the game window and variables.
        - root: The main tkinter window.
        """
        self.root = root
        self.deck = None
        self.player_hand = None
        self.dealer_hand = None

        # Initialize UI components as instance attributes
        self.dealer_frame = None
        self.player_frame = None
        self.dealer_score_label = None
        self.player_score_label = None
        self.result_label = None
        self.start_button = None
        self.new_game_button = None
        self.stand_button = None
        self.hit_button = None
        self.setup_ui()  # Set up the UI in the __init__

    def setup_ui(self):
        """Set up the tkinter UI, including frames, buttons, and labels."""
        self.root.title("Blackjack Game")
        self.root.geometry("640x480")

        # Frames for displaying dealer and player cards
        self.dealer_frame = tk.Frame(self.root, bg="green")
        self.dealer_frame.pack(pady=10)

        self.player_frame = tk.Frame(self.root, bg="green")
        self.player_frame.pack(pady=10)

        # Labels for displaying scores
        self.dealer_score_label = tk.Label(self.root, text="Dealer Score: 0")
        self.dealer_score_label.pack()

        self.player_score_label = tk.Label(self.root, text="Player Score: 0")
        self.player_score_label.pack()

        # Result message area
        self.result_label = tk.Label(self.root, text="", fg="blue")
        self.result_label.pack(pady=10)

        # Buttons for starting and resetting games
        self.start_button = tk.Button(self.root, text="Start Game", command=self.start_game)
        self.start_button.pack(pady=10)

        self.new_game_button = tk.Button(self.root, text="New Game", command=self.new_game, state=tk.DISABLED)
        self.new_game_button.pack(pady=10)

        # Buttons for game actions (Hit/Stand), initially disabled
        self.hit_button = tk.Button(self.root, text="Hit", command=self.hit, state=tk.DISABLED)
        self.hit_button.pack(side="left", padx=10)

        self.stand_button = tk.Button(self.root, text="Stand", command=self.stand, state=tk.DISABLED)
        self.stand_button.pack(side="right", padx=10)

    def start_game(self):
        """Start the game, initialize deck and hands, and deal initial cards."""
        self.deck = Deck()
        self.deck.shuffle()

        self.player_hand = Hand()
        self.dealer_hand = Hand(dealer=True)

        # Deal two cards to both the player and the dealer
        for _ in range(2):
            self.player_hand.add_card(self.deck.deal(1))
            self.dealer_hand.add_card(self.deck.deal(1))

        # Enable hit and stand buttons
        self.hit_button.config(state=tk.NORMAL)
        self.stand_button.config(state=tk.NORMAL)
        self.new_game_button.config(state=tk.NORMAL)
        self.start_button.config(state=tk.DISABLED)

        # Update UI to show initial cards
        self.update_ui(reveal_dealer_card=False, skip_calculate_hidden_card=True)

    def new_game(self):
        """Reset the game to start a new round."""
        # Clear the hands and deck
        self.deck = Deck()
        self.deck.shuffle()
        self.player_hand = Hand()
        self.dealer_hand = Hand(dealer=True)

        # Reset UI components
        self.result_label.config(text="")

        # Deal new cards
        for _ in range(2):
            self.player_hand.add_card(self.deck.deal(1))
            self.dealer_hand.add_card(self.deck.deal(1))

        self.update_ui(reveal_dealer_card=False, skip_calculate_hidden_card=True)

        # Enable hit and stand buttons
        self.hit_button.config(state=tk.NORMAL)
        self.stand_button.config(state=tk.NORMAL)

    def hit(self):
        """Player chooses to hit and draws a new card."""
        print("hit")
        self.player_hand.add_card(self.deck.deal(1))
        self.update_ui(reveal_dealer_card=False, skip_calculate_hidden_card=True)
        print("calculating player score")
        if self.player_hand.get_value() > 21:
            self.update_ui()
            self.show_message("You busted! Dealer wins!")
            self.end_game()

    def stand(self):
        """Player chooses to stand and the dealer plays."""
        print("stand")
        self.dealer_play()

    def dealer_play(self):
        """Dealer's turn to play automatically after the player stands."""
        print("calculating dealer score less than 17")
        while self.dealer_hand.get_value(skip_calculate_hidden_card=False) < 17:
            print(f"dealer score calculated is less than 17")
            self.dealer_hand.add_card(self.deck.deal(1))
            self.update_ui()
        print("calculating dealer score greater than 21")
        if self.dealer_hand.get_value(skip_calculate_hidden_card=False) > 21:
            self.update_ui()
            print(f"dealer score calculated is greater than 21")
            self.show_message("Dealer busted! You win!")
        else:
            self.check_winner()

    def check_winner(self):
        """Determine the winner based on hand values."""
        print("calculating player score between 17 and 21")
        player_score = self.player_hand.get_value()
        print(f"player score calculated {player_score}")
        print("calculating dealer score between 17 and 21")
        dealer_score = self.dealer_hand.get_value(skip_calculate_hidden_card=False)
        print(f"dealer score calculated {dealer_score}")

        if player_score > dealer_score:
            self.update_ui()
            self.show_message("You win!")
        elif player_score == dealer_score:
            self.update_ui()
            self.show_message("It's a tie!")
        else:
            self.update_ui()
            self.show_message("Dealer wins!")
        self.end_game()

    def update_ui(self, reveal_dealer_card=True, skip_calculate_hidden_card=False):
        """Update the UI with the latest card and score details."""
        # Clear the frames first (to avoid showing old cards)
        for widget in self.dealer_frame.winfo_children():
            widget.destroy()
        for widget in self.player_frame.winfo_children():
            widget.destroy()
        # Display player and dealer cards
        self.player_hand.display(self.player_frame)
        self.dealer_hand.display(self.dealer_frame, reveal_dealer_card)  # Dealer's second card hidden

        # Update the score labels
        print(skip_calculate_hidden_card)
        self.dealer_score_label.config(text=f"Dealer Score: {self.dealer_hand.get_value(skip_calculate_hidden_card)}")
        self.player_score_label.config(text=f"Player Score: {self.player_hand.get_value()}")

    def show_message(self, message):
        """Display a message in the UI."""
        self.result_label.config(text=message)

    def end_game(self):
        """Disable hit and stand buttons at the end of the game."""
        self.hit_button.config(state=tk.DISABLED)
        self.stand_button.config(state=tk.DISABLED)
