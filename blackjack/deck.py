from blackjack.variables.suits import suits
from blackjack.variables.suits import face_cards
from blackjack.card import Card
from random import shuffle

try:
    import tkinter as tk
except ImportError:  # python 2
    import Tkinter as tk


class Deck:
    def __init__(self):
        self.cards = []
        self.extension = "ppm"
        for suit in suits:
            # first the number cards 1 to 10
            for value in range(1, 11):
                name = 'blackjack/cards/{}_{}.{}'.format(str(value), suit, self.extension)
                image = tk.PhotoImage(file=name)
                self.cards.append(Card(value, image))

            # next the face cards
            for card in face_cards:
                face_card_value = 10
                name = 'blackjack/cards/{}_{}.{}'.format(str(card), suit, self.extension)
                image = tk.PhotoImage(file=name)
                self.cards.append(Card(face_card_value, image))

    def shuffle(self):
        """Shuffle the deck."""
        shuffle(self.cards)

    def deal(self, number):
        """
        Deal a number of cards from the deck.
        Returns a list of Card objects.
        """
        cards_dealt = []
        for _ in range(number):
            if len(self.cards) > 0:
                cards_dealt.append(self.cards.pop())
        return cards_dealt
