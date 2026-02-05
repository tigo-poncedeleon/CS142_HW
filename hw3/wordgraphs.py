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
from typing import Optional
from graph import UndirectedGraph


class PrecompGraph(UndirectedGraph):
    """
    Class to represent a graph over words in a language.
    Words are vertices.
    Edges connect words of the same length that are identical except at one
    letter.
    Vertices and information about adjacent vertices are explicitly stored.
    """

    def __init__(self, wordfile: str, maxlen: int):
        """Construct a new graph based on the specified file listing words,
           ignoring any words longer than specified length"""
        self._adjacent : dict[str, set[str]] = {}
        valid_words : list[str] = []

        with open(wordfile, 'r') as f:
            for line in f:
                word = line.strip().lower()
                if len(word) <= maxlen and word.isalpha():
                    valid_words.append(word)

        for word in valid_words:
            self._adjacent[word] = set()

        num_words = len(valid_words)
        for i in range(num_words):
            word1 = valid_words[i]
            for j in range(i + 1, num_words):
                word2 = valid_words[j]

                if len(word1) == len(word2):
                    if self._is_adjacent(word1, word2):
                        self._adjacent[word1].add(word2)
                        self._adjacent[word2].add(word1)
        
    def _is_adjacent(self, w1: str, w2: str) -> bool:
        diff_count = 0
        for i in range(len(w1)):
            if w1[i] != w2[i]:
                diff_count += 1
            if diff_count > 1:
                return False
        return diff_count == 1

    def adjacent(self, vertex: str) -> set[str]:
        return self._adjacent.get(vertex, set())

    def is_actual_word(self, vertex: str) -> bool:
        return vertex in self._adjacent

    def degree(self, vertex: str) -> int:
        if vertex in self._adjacent:
            return len(self._adjacent[vertex])
        return 0


class LetterSeqGraph(UndirectedGraph):
    """
    Class to represent a graph over strings comprised exclusively of
    lower-case letters.
    Strings, representing pseudo-words, are vertices.
    Edges connect strings of the same length that are identical except at one
    letter.
    Adjacency is determined on demand and not stored.
    """

    def __init__(self, wordfile: str):
        """Construct a new graph based on the specified file listing words"""
        self._real_words: set[str] = set()

        with open(wordfile, 'r') as f:
            for line in f:
                word = line.strip().lower()
                if word.isalpha():
                    self._real_words.add(word)
        
    def adjacent(self, vertex: str) -> set[str]:
        neighbors = set()
        letters = "abcdefghijklmnopqrstuvwxyz"

        for i in range(len(vertex)):
            for char in letters:
                if char != vertex[i]:
                    new_word = vertex[:i] + char + vertex[i+1:]
                    neighbors.add(new_word)
        return neighbors

    def is_actual_word(self, vertex: str) -> bool:
        return vertex in self._real_words

    def degree(self, vertex: str) -> int:
        return len(vertex) * 25


class LazyGraph(UndirectedGraph):
    """
    Class to represent a graph over words in a language.
    Words are vertices.
    Edges connect words of the same length that are identical except at one
    letter.
    Adjacency is determined on demand and not stored.
    """
    def __init__(self, wordfile: str):
        self._real_words: set[str] = set()

        with open(wordfile, 'r') as f:
            for line in f:
                word = line.strip().lower()
                if word.isalpha():
                    self._real_words.add(word)
    
    def adjacent(self, vertex: str) -> set[str]:
        neighbors = set()
        alphabet = "abcdefghijklmnopqrstuvwxyz"

        for i in range(len(vertex)):
            for char in alphabet:
                if char != vertex[i]:
                    candidate = vertex[:i] + char + vertex[i+1:]
                    if self.is_actual_word(candidate):
                        neighbors.add(candidate)
        
        return neighbors

    def is_actual_word(self, vertex: str) -> bool:
        return vertex in self._real_words

    def degree(self, vertex: str) -> int:
        return len(self.adjacent(vertex))

    


def variations(graph: UndirectedGraph, start: str, distance: int,
               same_spot: bool = True) -> set[str]:
    """Determine the set of words in a graph the given distance away from the
       given starting vertex.
       If same_spot is True, the same index can be changed multiple times"""
    if distance == 0:
        return {start} if graph.is_actual_word(start) else set()

    visited = {(start, frozenset())}
    current_layer = {(start, frozenset())}

    for _ in range(distance):
        next_layer = set()
        for word, changed_indices in current_layer:
            for neighbor in graph.adjacent(word):
                idx = -1
                for i in range(len(word)):
                    if word[i] != neighbor[i]:
                        idx = i
                        break

                if same_spot or (idx not in changed_indices):
                    new_indices = changed_indices | {idx}
                    state = (neighbor, frozenset(new_indices))

                    if state not in visited:
                        visited.add(state)
                        next_layer.add(state)
        
        if not next_layer:
            return set()
        current_layer = next_layer

    return {w for w, indices in current_layer if graph.is_actual_word(w)}


def shortest_word_path(
    graph: UndirectedGraph, start: str, dest: str
) -> Optional[list[str]]:
    """Determine the shortest path between words in a graph, if a path exists.
       If there is more than one shortest path, one is chosen arbitrarily.
       If no paths exist, none is returned."""
    if not graph.is_actual_word(start) or not graph.is_actual_word(dest):
        return None

    if start == dest:
        return [start]

    queue = [start]
    parents : dict[str, Optional[str]] = {start: None}

    while len(queue) > 0:
        current_word = queue.pop(0)

        for neighbor in graph.adjacent(current_word):
            if neighbor not in parents:
                parents[neighbor] = current_word
                queue.append(neighbor)

                if neighbor == dest:
                    path = []
                    step : Optional[str] = dest
                    while step is not None:
                        path.append(step)
                        step = parents[step]
                    return path[::-1]

    return None
                    