"""
CMSC 14200, Spring 2025
Homework #1, Task 4C (tests)

People Consulted:
   List anyone (other than the course staff) that you consulted about
   this assignment.

Online resources consulted:
   List the URLs of any online resources other than the course text and
   the official Python language documentation that you used to complete
   this assignment.
"""

from task4 import Card


def test_task4_no_overlapping_features() -> None:
    """
    Write a test that creates two cards with no overlapping feature names.
    Check that conflicting_features returns the correct value (which is
    the empty dictionary).
    """
    card1 = Card({"color": "red", "shape": "circle", "number": "3"})
    card2 = Card({"height": "7", "name": "john", "age": "25"})
    assert card1.conflicting_features(card2.features) == {}


def test_task4_no_conflicting_features() -> None:
    """
    Write a test that creates two cards with one common feature and
    no conflicting features. Check that conflicting_features returns
    the correct value (which is the empty dictionary).
    """
    card1 = Card({"color": "red", "shape": "circle", "number": "3"})
    card2 = Card({"color": "red", "name": "john", "age": "25"})
    assert card1.conflicting_features(card2.features) == {}


def test_task4_one_conflicting_feature() -> None:
    """
    Write a test that creates two cards with two common feature names,
    called "shape" and "number". The two cards should have the same value,
    "square", for "shape". That is, {"shape": "square"} is a common feature.
    For "number", the two cards should have different values, "1" and "7".
    Check that conflicting_features returns a dictionary that maps "number"
    to a pair with "1" and "7".
    """
    card1 = Card({"shape": "square", "number": "1", "size": "large"})
    card2 = Card({"shape": "square", "number": "7", "age": "25"})
    assert card1.conflicting_features(card2.features) == {'number': ('1', '7')}


def test_task4_two_conflicting_features() -> None:
    """
    Write a test that creates two cards with three conflicting features,
    and check that conflicting_features returns the correct value.
    """
    card1 = Card({"shape": "square", "number": "1", "size": "l"})
    card2 = Card({"shape": "box", "number": "7", "size": "s"})
    assert card1.conflicting_features(card2.features) == \
        {'shape': ('square', 'box'), 'number': ('1', '7'), 'size': ('l', 's')}
