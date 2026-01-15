"""
CMSC 14200, Winter 2026
Homework #1, Task #3

People Consulted:
   List anyone (other than the course staff) that you consulted about
   this assignment.

Online resources consulted:
   List the URLs of any online resources other than the course text and
   the official Python language documentation that you used to complete
   this assignment.
"""

from tree import TreeNode

def increasing_paths(t: TreeNode) -> list[list[int]]:
    """
    Given a tree, produce a list of all root-to-leaf paths where the values
    in the path are in increasing order.

    Args:
        t: Tree

    Returns: List of all root-to-leaf paths (where each path is a list
       of root-to-leaf values) where the values in the path are in increasing
       order
    """
    results = []

    def tree_path_lists(current_node: TreeNode, path_list: list[int]) -> None:
        new_path = path_list + [current_node.value]
        
        if not current_node.children:
            results.append(new_path)
        else:
            for child in current_node.children:
                if child.value > current_node.value:
                    tree_path_lists(child, new_path)
    
    tree_path_lists(t, [])
    return results

