class Card:
    def __init__(self, value, image):
        """
        Initialize a card with a value and an image.
        - value: the numerical value of the card (Ace = 1, face cards = 10).
        - image: a tkinter PhotoImage object representing the card image.
        """
        self.value = value
        self.image = image
