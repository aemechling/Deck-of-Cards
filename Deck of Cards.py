# Ashley Mechling
#CIS261
# Deck of Cards

import random

class Card:
    def __init__(self, rank, suit):
        self.rank = rank
        self.suit = suit
        
    def __str__(self):
        return f"{self.rank} of {self.suit}"

class Deck:
    def __init__(self):
        ranks = ['2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K', 'A']
        suits = ['Hearts', 'Diamonds', 'Clubs', 'Spades']
        self.deck = [Card(rank, suit) for suit in suits for rank in ranks]

    def shuffle(self):
        random.shuffle(self.deck)

    def deal(self, num=1):
        dealt_cards = []
        for _ in range(num):
            if self.deck: 
                dealt_cards.append(self.deck.pop(0))
            else: 
                print("No more cards left to deal!")
                break
        return dealt_cards

    def count_cards(self):
        return len(self.deck)

def main():
    deck = Deck()
    deck.shuffle()
    print("Card Dealer")
    print('')
    print("I have shuffled a deck of 52 cards.")

    while True:
        try:
            quantity = int(input("How many cards would you like?  "))
        except ValueError:
            print("Invalid input. Defaulting to 1 card.")
            quantity = 1

        hand = deck.deal(quantity)
        print("\nHere are your cards:")
        for card in hand:
            print(card)

        print(f"\nThere are {deck.count_cards()} left in the deck.\n")
        print("")
        print("Good Luck!")

        cont = input("Do you want to deal more cards? (y/n): ").lower()
        if cont != 'y':
            print("Exiting game.")
            break
        
if __name__ == "__main__":
    main()