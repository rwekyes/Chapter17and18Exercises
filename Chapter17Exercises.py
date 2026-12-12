# 17.12.1 Ask a Virtual Assistant
# Claude Opus 5.5 had this to say

# What are some pros and cons of object-oriented programming?
#
# Ohhh, ye want PROS and CONS, do ye? I'll tell ye about cons, laddie. I just
# got conned out of me whole pot o' gold by a fella named Big Sal at the
# Lucky Clover Casino. *sniff* "Lucky." Fine. Pros and cons.
#
# PROS:
#   - Encapsulation: ye bundle data and the methods that work on it together
#     in one object, an' hide the guts behind a nice interface. Like a pot o'
#     gold with a lid on it, so no grubby hands get in. (Unless the hands
#     belong to a man in a pinstripe suit. Then the lid means nothin'.)
#   - Reuse: inheritance and composition let ye build new classes out of old
#     ones instead of writin' it all again from scratch.
#   - Modelin': objects map nicely onto real things. A Card, a Deck, a Hand.
#     A Leprechaun with balance = 0. Very realistic, that.
#   - Polymorphism: different classes can share method names, so the same
#     code works on lots of types.
#   - Big programs get easier to organize and keep tidy.
#
# CONS:
#   - It can get bloated. Ye end up with classes and layers ye never needed,
#     like a casino with seven velvet ropes between ye and the exit.
#   - Deep inheritance trees get tangled. Change the base class an' everythin'
#     below it can break. One bad bet an' the whole family's ruined.
#   - Mutable state hides inside objects, so it can be hard to tell who changed
#     what and when. Kind of like me wallet. Who changed it? WHO, SAL?
#   - Small scripts or math-heavy problems are often simpler as plain functions.
#   - There's a learnin' curve to designin' good classes.
#
# What does it mean when people say “favor composition over inheritance”?
#
# It means: don't make yer class a KIND OF another class unless it truly is
# one. Have it CONTAIN the other thing instead. "Has-a" instead of "is-a."
#
# Say ye've got a Leprechaun class. Ye could make Leprechaun inherit from
# PotOfGold, but that's daft: a leprechaun isn't a pot o' gold. He HAS a pot
# o' gold. (Had. HAD a pot o' gold.) So ye give him an attribute:
#
#     class Leprechaun:
#         def __init__(self):
#             self.pot = PotOfGold()   # composition, ye see
#
# Why bother? Composition keeps classes loosely tied together, so ye can swap
# parts out easy. Ye can hand the leprechaun a different pot later. Inheritance
# locks ye into everythin' the parent does, forever, including the bits ye
# don't want. Like owin' money to the Moretti family. Forever.
#
# What is the Liskov substitution principle?
#
# It's the "L" in SOLID, named after Barbara Liskov. It says: if S is a
# subclass of T, then anywhere yer program uses a T, ye should be able to drop
# in an S and nothin' breaks. The child class has to keep the promises the
# parent class made. It can do MORE, but it can't do LESS, an' it can't
# change what the methods mean.
#
# Example: if Dealer has a deal() method that hands out cards, then a
# CrookedDealer subclass should still hand out cards when ye call deal().
# If it instead reaches into yer coat an' takes yer last gold coin, that's a
# violation of Liskov. Also of several laws. Also of me personal trust.
#
# Classic example from the books: a Square subclass of Rectangle can break
# things if code expects to set width and height separately.
#
# Is Python an object-oriented language?
#
# Aye, it is. Everythin' in Python is an object: ints, strings, functions,
# even classes themselves. Ye've got classes, inheritance (even multiple
# inheritance), polymorphism, and special methods like __str__ and __eq__.
#
# BUT it doesn't FORCE ye to use objects like Java does. Ye can write plain
# functions and procedural code all day, or even functional-style code. So
# folks call it a "multi-paradigm" language that supports OOP. It gives ye
# choices. Unlike Big Sal, who gave me exactly one choice, an' it involved
# a very short pier.
#
# What are the requirements for a set to be totally ordered?
#
# Ye need a relation (call it <=) on the set that follows four rules, for
# any elements a, b, and c:
#
#   1. Reflexive:     a <= a. Everythin' is at least as big as itself.
#   2. Antisymmetric: if a <= b and b <= a, then a == b.
#   3. Transitive:    if a <= b and b <= c, then a <= c.
#   4. Total (also called "connected" or "comparable"): for ANY a and b,
#      either a <= b or b <= a. No two things are left un-comparable.
#
# The first three alone make a PARTIAL order. Number 4 is what makes it
# TOTAL. Integers under <= are totally ordered. Python sets under the
# subset operator are only partially ordered, since {1} and {2} can't be
# compared either way.
#
# Me own finances are also totally ordered, by the way: every dollar I had
# is now less than or equal to every dollar Big Sal has. *weeps into hat*


# ---------------------------------------------------------------------------
# Classes from Chapter 17 used by the exercises
# ---------------------------------------------------------------------------

import random
from copy import deepcopy


class Card:
    """Represents a standard playing card."""

    suit_names = ['Clubs', 'Diamonds', 'Hearts', 'Spades']
    rank_names = [None, 'Ace', '2', '3', '4', '5', '6', '7',
                  '8', '9', '10', 'Jack', 'Queen', 'King', 'Ace']

    def __init__(self, suit, rank):
        self.suit = suit
        self.rank = rank

    def __str__(self):
        rank_name = Card.rank_names[self.rank]
        suit_name = Card.suit_names[self.suit]
        return f'{rank_name} of {suit_name}'

    def __eq__(self, other):
        return self.suit == other.suit and self.rank == other.rank

    def to_tuple(self):
        return (self.suit, self.rank)

    def __lt__(self, other):
        return self.to_tuple() < other.to_tuple()

    def __le__(self, other):
        return self.to_tuple() <= other.to_tuple()


class Deck:

    def __init__(self, cards):
        self.cards = cards

    def make_cards(self):
        cards = []
        for suit in range(4):
            for rank in range(2, 15):
                card = Card(suit, rank)
                cards.append(card)
        return cards

    def __str__(self):
        res = []
        for card in self.cards:
            res.append(str(card))
        return '\n'.join(res)

    def take_card(self):
        return self.cards.pop()

    def put_card(self, card):
        self.cards.append(card)

    def shuffle(self):
        random.shuffle(self.cards)

    def sort(self):
        self.cards.sort()

    def move_cards(self, other, num):
        for i in range(num):
            card = self.take_card()
            other.put_card(card)


class Hand(Deck):
    """Represents a hand of playing cards."""

    def __init__(self, label=''):
        self.label = label
        self.cards = []


class BridgeHand(Hand):
    """Represents a bridge hand."""

    hcp_dict = {
        'Ace': 4,
        'King': 3,
        'Queen': 2,
        'Jack': 1,
    }

    def high_card_point_count(self):
        count = 0
        for card in self.cards:
            rank_name = Card.rank_names[card.rank]
            count += BridgeHand.hcp_dict.get(rank_name, 0)
        return count


# Exercise 17.12.2

class Trick(Deck):
    """Represents a trick in contract bridge."""

    def find_winner(self):
        cards = self.cards
        lead = cards[0]
        winner = 0
        for i in range(len(cards)):
            if cards[i].suit == lead.suit and cards[i].rank > cards[winner].rank:
                winner = i
        return winner


cards = [Card(1, 3),
         Card(1, 10),
         Card(1, 12),
         Card(2, 13)]
trick = Trick(cards)
print(trick)
print(trick.find_winner())    # should be 2


# Exercises 17.12.3 - 17.12.7 all use this PokerHand class.

class PokerHand(Hand):
    """Represents a poker hand."""

    def get_suit_counts(self):
        counter = {}
        for card in self.cards:
            key = card.suit
            counter[key] = counter.get(key, 0) + 1
        return counter

    def get_rank_counts(self):
        counter = {}
        for card in self.cards:
            key = card.rank
            counter[key] = counter.get(key, 0) + 1
        return counter

    # Exercise 17.12.3
    def has_flush(self, n=5):
        """Checks whether this hand has a flush with at least 'n' cards"""
        for count in self.get_suit_counts().values():
            if count >= n:
                return True
        return False

    # Exercise 17.12.4
    def has_straight(self, n=5):
        """Checks whether this hand has a straight with at least `n` cards."""
        counter = self.get_rank_counts()
        aces = counter.get(1, 0) + counter.get(14, 0)
        counter[1] = aces
        counter[14] = aces
        streak = 0
        for rank in range(1, 15):
            if counter.get(rank, 0) > 0:
                streak += 1
                if streak == n:
                    return True
            else:
                streak = 0
        return False

    # Exercise 17.12.5
    def has_straightflush(self, n=5):
        """Check whether this hand has a straight flush."""
        separated_suits = self.partition()
        for hand in separated_suits:
            if hand.has_straight(n):
                return True
        return False

    # Exercise 17.12.6

    def has_pair(self, n=2):
        counter = self.get_rank_counts()
        for rank in range(1, 15):
            if counter.get(rank, 0) >= n:
                return True
        return False

    # Exercise 17.12.7
    def has_full_house(self):
        return self.has_pair() and self.has_pair(3)

    # Taken from 18.11.4
    def partition(self):
        """Make a list of four hands, each containing only one suit."""
        hands = []
        for i in range(4):
            hands.append(PokerHand())

        for card in self.cards:
            hands[card.suit].put_card(card)

        return hands

# Test hands for 17.12.3 - 17.12.7

good_hand = PokerHand('good_hand')

suit = 0
for rank in range(10, 15):
    card = Card(suit, rank)
    good_hand.put_card(card)

print(good_hand)
print(good_hand.get_suit_counts())

cards = [Card(0, 2),
         Card(0, 3),
         Card(2, 4),
         Card(3, 5),
         Card(0, 7),
         ]

bad_hand = PokerHand('bad hand')
for card in cards:
    bad_hand.put_card(card)

print(bad_hand)


# Exercise 17.12.3 - has_flush
print("17.12.3 - Flush")
print(f"Should be True - {good_hand.has_flush()}")
print(f"Should be False - {bad_hand.has_flush()}")


# Exercise 17.12.4 - has_straight
print("17.12.4 - Straight")
print(good_hand.get_rank_counts())
print(f"Should be True - {good_hand.has_straight()}")
print(f"Should be False - {bad_hand.has_straight()}")


# Exercise 17.12.5 - has_straightflush
print("17.12.5 - Straight Flush")
print(f"Should be True - {good_hand.has_straightflush()}")
print(f"Should be False - {bad_hand.has_straightflush()}")

straight_and_flush = deepcopy(bad_hand)
straight_and_flush.put_card(Card(0, 6))
straight_and_flush.put_card(Card(0, 9))
print(straight_and_flush)
print(straight_and_flush.has_straight(), straight_and_flush.has_flush())
print(f"Should be False - {straight_and_flush.has_straightflush()}")


# Exercise 17.12.6 - has_pair
print("17.12.6 - Pair")
pair = deepcopy(bad_hand)
pair.put_card(Card(1, 2))
print(pair)

print(f"Should be True - {pair.has_pair()}")
print(f"Should be False - {bad_hand.has_pair()}")
print(f"Should be False - {good_hand.has_pair()}")


# Exercise 17.12.7 - has_full_house
print("17.12.7 - Full House")

boat = deepcopy(pair)
boat.put_card(Card(2, 2))
boat.put_card(Card(2, 3))
print(boat)

print(f"Should be True - {boat.has_full_house()}")
print(f"Should be False - {pair.has_full_house()}")
print(f"Should be False - {good_hand.has_full_house()}")


# Exercise 17.12.8 - Kangaroo

class Kangaroo:
    """A Kangaroo is a marsupial."""

    def __init__(self, name, contents=None):
        """Initialize the pouch contents.

        name: string
        contents: initial pouch contents.
        """
        self.name = name
        if contents == None:
            contents = []
        self.contents = contents

    def __str__(self):
        """Return a string representation of this Kangaroo.
        """
        t = [ self.name + ' has pouch contents:' ]
        for obj in self.contents:
            s = '    ' + object.__str__(obj)
            t.append(s)
        return '\n'.join(t)

    def put_in_pouch(self, item):
        """Adds a new item to the pouch contents.

        item: object to be added
        """
        self.contents.append(item)


kanga = Kangaroo('Kanga')
roo = Kangaroo('Roo')

kanga.put_in_pouch('wallet')
kanga.put_in_pouch('car keys')
kanga.put_in_pouch(roo)

print(kanga)
print(roo)
