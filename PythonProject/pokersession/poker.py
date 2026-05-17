from deck import Deck

class PokerHand:
    def _init_(self):
        """
        Create a brand-new Deck, shuffle it and deal 5 cards!
        """
        deck = Deck() # create a new Deck
        deck.shuffle() # shuffle the deck
        self._cards = [] # create an empty hand
        for _ in range(5): # we deal 5 cards!!
            self._cards.append(deck.deal()) # add a card to the hand, until 5

    @property
    def cards(self):
        return tuple(self._cards)

    def _str_(self):
        return str(self.cards)

    @property
    def is_flush(self):
        first_card_suit = self._cards[0].suit
        for i in range(1, 5):
            if first_card_suit != self._cards[i].suit:
                return False
        return True

iterations = 0
while True:
    hand = PokerHand()
    iterations += 1
    if hand.is_flush:
        print(hand)
        print("Done it in", iterations)
        break

hand = PokerHand()
print(hand)