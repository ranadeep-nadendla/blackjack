try:
    import tkinter as tk
except ImportError:  # python 2
    import Tkinter as tk


class Hand:
    def __init__(self, dealer=False):
        """
        Initialize the hand.
        - dealer: Boolean flag for whether the hand belongs to the dealer.
        """
        self.cards = []
        self.value = 0
        self.dealer = dealer
        self.has_ace = False

    def add_card(self, cards):
        """Add a list of cards to the hand."""
        self.cards.extend(cards)

    def calculate_value(self, skip_calculate_hidden_card):
        """
        Calculate the total value of the hand.
        - hidden_card: If True, exclude the second card (used for dealer's hidden card).
        """
        self.value = 0

        for index, card in enumerate(self.cards):
            print(card.value)
            if skip_calculate_hidden_card and index == 1 and self.dealer:
                continue  # Skip the hidden card

            if card.value == 1 and not self.has_ace:
                self.has_ace = True
                card.value = 11  # Treat Ace as 11 initially
            self.value += card.value

        if self.has_ace and self.value > 21:
            self.value -= 10  # Convert Ace from 11 to 1 if busting

    def get_value(self, skip_calculate_hidden_card=True):
        """Get the total value of the hand."""
        self.calculate_value(skip_calculate_hidden_card)
        return self.value

    def is_blackjack(self):
        """Return True if the hand is a blackjack (value equals 21)."""
        return self.get_value() == 21

    def display(self, frame, reveal_dealer_card=True):
        """
        Display the hand using tkinter Labels to show card images.
        - frame: The tkinter frame to display the cards.
        - hidden_card: If True, hide the first card (for dealer's hidden card).
        """

        for i, card in enumerate(self.cards):
            if self.dealer and not reveal_dealer_card and i == 1:
                tk.Label(frame, text="Hidden Card", relief="solid").pack(side="left")
            else:
                label = tk.Label(frame, image=card.image)
                label.pack(side="left")
