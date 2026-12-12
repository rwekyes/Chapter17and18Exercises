# 18.11.1 Ask a Virtual Assistant
# Claude Opus 5.5 is boldy going places

# “What are the methods and operators of Python’s set class?”
#
# *leans on bar, adjusts velour collar* Well, hello there, you magnificent
# six-eyed creature. Captain Zapp Brannigan. Perhaps you've heard of me. You
# asked about sets? I find that sets are a lot like my heart: unordered, full
# of unique elements, and no duplicates. Especially you, baby.
#
# Methods:
#   add(x), remove(x) (KeyError if missing), discard(x) (no error),
#   pop() (removes an arbitrary element), clear(), copy(),
#   union(), intersection(), difference(), symmetric_difference(),
#   update(), intersection_update(), difference_update(),
#   symmetric_difference_update(),
#   issubset(), issuperset(), isdisjoint()
#
# Operators:
#   a | b   union                a |= b   update in place
#   a & b   intersection         a &= b
#   a - b   difference           a -= b
#   a ^ b   symmetric difference a ^= b
#   a <= b  subset               a < b    proper subset
#   a >= b  superset             a > b    proper superset
#   x in a  membership           len(a)   size
#
# You and me? That's an intersection I'd like to explore.
#
# “What are the methods and operators of Python’s Counter class?”
#
# Ah, Counter. From the collections module. It's a dict subclass that counts
# things. Like how I count the number of times you've looked at me tonight.
# Which is zero. But Counter returns 0 for missing keys too, so we're
# basically compatible.
#
# Methods (on top of the normal dict ones):
#   elements()       an iterator repeating each key as many times as its count
#   most_common(n)   the n most common (key, count) pairs, highest first
#   update(other)    ADDS counts (unlike dict.update, which replaces)
#   subtract(other)  subtracts counts, can go zero or negative
#   total()          sum of all counts (Python 3.10+)
#   fromkeys()       deliberately not implemented, raises an error
#
# Operators:
#   c + d    add counts (drops results <= 0)
#   c - d    subtract counts (drops results <= 0)
#   c & d    intersection: min of each count
#   c | d    union: max of each count
#   +c, -c   keep only the positive / negative counts
#   ==, <, <=, >, >=  multiset comparisons (inclusion ones are 3.10+)
#
# My own most_common(1)? [('victories', 1_000_000)]. Kif, write that down.
#
# “What is the difference between a Python list comprehension and a generator expression?”
#
# A list comprehension uses square brackets and builds the WHOLE list right
# now, in memory:
#
#     squares = [x * x for x in range(10)]
#
# A generator expression uses parentheses and is lazy. It makes values one at
# a time, only when you ask, and remembers almost nothing:
#
#     squares = (x * x for x in range(10))
#
# List comprehension: reusable, indexable, has len(), costs memory.
# Generator expression: one pass only, no indexing, but tiny memory use. Great
# for huge or infinite data, or feeding straight into sum(), max(), any().
#
# I'm like a list comprehension, baby. Everything I've got, delivered all at
# once. Some say "too much." I say "efficient."
#
# “When should I use Python’s namedtuple rather than define a new class?”
#
# Use namedtuple when you need a simple, lightweight RECORD: a few named
# fields, no real behavior, and it never changes. Like a Point(x, y) or a
# Card(rank, suit).
#
#   - It's immutable, so it's hashable and can be a dict key or set element.
#   - It works anywhere a tuple works: unpacking, indexing, comparisons.
#   - It's light on memory and you get __repr__ and __eq__ for free.
#
# Define a real class when you need methods with real logic, mutable state,
# validation, or inheritance hierarchies. (These days dataclasses are a nice
# middle ground too.)
#
# Me? I'm a full class. Many methods. Several of them are named seduce().
# Most of them raise NotImplementedError. Not tonight though.
#
# “What are some uses of packing and unpacking keyword arguments?”
#
# Packing: **kwargs in a function definition collects any extra keyword
# arguments into a dict. Unpacking: **some_dict in a call spreads a dict out
# into keyword arguments. Uses include:
#
#   - Wrappers and decorators that pass along whatever arguments they get:
#         def wrapper(*args, **kwargs): return func(*args, **kwargs)
#   - Passing options through to a parent class: super().__init__(**kwargs)
#   - Calling a function with settings stored in a dict: connect(**config)
#   - Functions that take flexible optional settings, like plotting libraries
#   - Merging dictionaries: combined = {**defaults, **overrides}
#   - Filling in format strings: "{name} is {age}".format(**person)
#
# Here's how I'd unpack my feelings for you: **{"charm": 11, "humility": 0,
# "available": True}. Hold your applause.
#
# “How does unittest do test discovery?”
#
# You run "python -m unittest discover" (or just "python -m unittest" with no
# arguments). Then unittest:
#
#   1. Starts in the start directory (default: the current directory, ".").
#   2. Looks for files matching the pattern (default: "test*.py").
#   3. Recurses into subdirectories that are importable packages (they need an
#      __init__.py file).
#   4. Imports each matching module and finds every subclass of
#      unittest.TestCase.
#   5. Runs every method in those classes whose name starts with "test".
#
# You can change things with -s (start dir), -p (pattern), and -t (top level
# dir). A module can also define a load_tests() function to customize it.
#
# Speaking of discovery, I've discovered something too: you. Unlike unittest,
# I don't need a file pattern. I just follow my instincts. And your scent.
#
# “Along with assertEqual, what are the most commonly used methods in unittest.TestCase?”
#
#   assertNotEqual(a, b)        assertTrue(x) / assertFalse(x)
#   assertIs(a, b) / assertIsNot(a, b)
#   assertIsNone(x) / assertIsNotNone(x)
#   assertIn(a, b) / assertNotIn(a, b)
#   assertIsInstance(obj, cls)
#   assertRaises(SomeError)     (usually as a "with" block)
#   assertAlmostEqual(a, b)     (for floats)
#   assertCountEqual(a, b)      (same elements, any order)
#   assertGreater / assertLess and friends
#
# Plus the setup helpers: setUp() and tearDown() run before and after each
# test, and subTest() runs lots of similar cases inside one test.
#
# assertTrue(you + me == destiny). It passes. I checked. Twice.
#
# “What are the pros and cons of doctest and unittest?”
#
# doctest PROS:
#   - Tests live right in the docstring, so they double as examples.
#   - Super quick to write for small functions.
#   - Keeps documentation honest: if the example breaks, the test fails.
# doctest CONS:
#   - Compares printed output as text, so it's fragile. Extra spaces, dict
#     order, or float formatting can make tests fail.
#   - Awkward for setup, complex cases, or testing exceptions.
#   - Lots of tests clutter up your docstrings.
#
# unittest PROS:
#   - Full framework: setUp/tearDown, test discovery, lots of assert methods.
#   - Scales to big projects and organizes tests into classes and files.
#   - Tests are separate from the code, so docstrings stay clean.
# unittest CONS:
#   - More boilerplate: classes, imports, self.assertWhatever everywhere.
#   - Slower to write for tiny checks.
#   - Tests don't serve as documentation the way doctests do.
#
# Many people use both: doctest for examples, unittest for real coverage.
#
# Now, I've given you my pros. My cons? I have none. So what do you say,
# gorgeous, my place? I have a pool shaped like my own face. ...No? Kif! Get
# the check. And the shuttle. And my dignity, it's under the stool somewhere.



import random
from collections import Counter, defaultdict
from doctest import run_docstring_examples


class Card:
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


class Deck:
    def __init__(self, cards):
        self.cards = cards

    # Changed for 18.11.7
    def __str__(self):
        return '\n'.join([str(card) for card in self.cards])

    def make_cards():
        cards = []
        for suit in range(4):
            for rank in range(2, 15):
                card = Card(suit, rank)
                cards.append(card)
        return cards

    def shuffle(self):
        random.shuffle(self.cards)

    def pop_card(self):
        return self.cards.pop()

    def add_card(self, card):
        self.cards.append(card)


class Hand(Deck):
    def __init__(self, label=''):
        self.label = label
        self.cards = []


def run_doctests(func):
    run_docstring_examples(func, globals(), name=func.__name__)


# Exercise 18.11.2

def uses_none(word, forbidden):
    """Checks whether a word avoid forbidden letters.

    >>> uses_none('banana', 'xyz')
    True
    >>> uses_none('apple', 'efg')
    False
    >>> uses_none('', 'abc')
    True
    """
    return not set(word).intersection(set(forbidden))


run_doctests(uses_none)


# Exercise 18.11.3

def can_spell(letters, word):
    """Check whether the letters can spell the word.

    >>> can_spell('table', 'belt')
    True
    >>> can_spell('table', 'late')
    True
    >>> can_spell('table', 'beet')
    False
    """
    letter_counter = Counter(letters)
    word_counter = Counter(word)
    for letter in word_counter:
        if word_counter[letter] > letter_counter[letter]:
            return False
    return True


run_doctests(can_spell)


# Exercise 18.11.4

class PokerHand(Hand):

    def partition(self):
        hands = defaultdict(PokerHand)
        for card in self.cards:
            hands[card.suit].add_card(card)
        return hands


cards = Deck.make_cards()
deck = Deck(cards)
deck.shuffle()

random_hand = PokerHand('random')

for i in range(7):
    card = deck.pop_card()
    random_hand.add_card(card)

print(random_hand)
print()

# Each hand printed here should contain cards of only one suit.
hand_dict = random_hand.partition()

for hand in hand_dict.values():
    print(hand)
    print()


# Exercise 18.11.5

def fibonacci(n):
    return n if n <= 1 else fibonacci(n-1) + fibonacci(n-2)


print(fibonacci(10))    # should be 55
print(fibonacci(20))    # should be 6765


# Exercise 18.11.6

known = {}
def binomial_memo(n, k):
    if (n, k) in known:
        return known[(n, k)]
    else:
        known[(n, k)] = 1 if k == 0 else 0 if n == 0 else binomial_memo(n-1, k) + binomial_memo(n-1, k-1)
        return known[(n,k)]

def binomial_coeff(n, k):
    return 1 if k == 0 else 0 if n == 0 else binomial_coeff(n-1, k) + binomial_coeff(n-1, k-1)


print(binomial_coeff(10, 4))    # should be 210
print(binomial_memo(10, 4))     # should be 210


# Exercise 18.11.7

# List comprehension in class definition above

cards = Deck.make_cards()
deck = Deck(cards)
print(deck)

