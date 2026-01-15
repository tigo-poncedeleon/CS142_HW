"""
CMSC 14200, Winter 2026
Homework #1, Task #2

People Consulted:
   List anyone (other than the course staff) that you consulted about
   this assignment.

Online resources consulted:
   List the URLs of any online resources other than the course text and
   the official Python language documentation that you used to complete
   this assignment.
"""

def merge_dictionaries(dicts: list[dict[str, int]]) -> dict[str, int]:
    """
    Merge a list of dictionaries into a single dictionary,
    where each key maps to the largest of the values of that
    key in the provided dictionaries.

    Args:
        dicts: A list of dictionaries to merge.

    Returns: Merged dictionary
    """
    biggest_dict: dict[str, int] = {}
    
    for d in dicts:
        for key in d:
            if key not in biggest_dict or d[key] > biggest_dict[key]:
                biggest_dict[key] = d[key]
    
    return biggest_dict