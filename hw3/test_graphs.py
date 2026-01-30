"""
CMSC 14200, Winter 2026
Homework #3

People Consulted:
   List anyone (other than the course staff) that you consulted about
   this assignment.

Online resources consulted:
   List the URLs of any online resources other than the course text and
   the official Python language documentation that you used to complete
   this assignment.
"""
from wordgraphs import PrecompGraph, variations, LetterSeqGraph


# Put your tests here

### Task 2B

G = PrecompGraph("web2", 4)

# T0
def test_task2a_T0_invalid_word():
    assert variations(G, "xyz", 1) == set()
    assert variations(G, "xyz", 2) == set()

# T1
def test_task2a_T1_dist_zero():
    assert variations(G, "cat", 0) == {"cat"}
    assert variations(G, "code", 0) == {"code"}

# T2
def test_task2a_T2_dist_one():
    assert variations(G, "cat", 1) == G.adjacent("cat")
    assert variations(G, "sky", 1) == G.adjacent("sky")

#T3
def test_task2a_T3_dist_two():
    result = variations(G, "dog", 2)
    assert "pot" in result
    assert "pig" in result
    assert "dit" in result
    assert "dog" not in result
    assert "dot" not in result

#T4
def test_task2a_T4_dist_three():
    result = variations(G, "cat", 3)
    assert "dog" in result
    assert "dog" in result
    assert "cot" not in result

### Task 4B
LSG = LetterSeqGraph("web2")

# Helper Function
def helper_generate_neighbors(word):
    expected = set()
    alphabet = "abcdefghijklmnopqrstuvwxyz"
    for i in range(len(word)):
        for char in alphabet:
            if char != word[i]:
                expected.add(word[:i] + char + word[i+1:])
    return expected

# T0
def test_task4a_T0_adj_len1():
    word = "z" 
    assert LSG.adjacent(word) == helper_generate_neighbors(word)

# T1
def test_task4a_T1_adj_len2():
    word = "qj"
    assert LSG.adjacent(word) == helper_generate_neighbors(word)

# T2
def test_task4a_T2_adj_len3():
    word = "qqq"
    assert LSG.adjacent(word) == helper_generate_neighbors(word)

# T3
def test_task4a_T3_adj_len2_real():
    word = "is" 
    assert LSG.adjacent(word) == helper_generate_neighbors(word)

# T4
def test_task4a_T4_degree_len1():
    assert LSG.degree("z") == 25

# T5
def test_task4a_T5_degree_len2():
    assert LSG.degree("qj") == 50

# T6
def test_task4a_T6_degree_len3():
    assert LSG.degree("qqq") == 75

# T7
def test_task4a_T7_degree_len2_real():
    assert LSG.degree("is") == 50

# T8
def test_task4a_T8_is_actual_true():
    assert LSG.is_actual_word("apple") is True

# T9
def test_task4a_T9_is_actual_false():
    assert LSG.is_actual_word("qwertyuiop") is False