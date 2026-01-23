"""
CMSC 14200, Winter 2026
Homework 2, Task 1

People Consulted:
   List anyone (other than the course staff) that you consulted about
   this assignment.

Online resources consulted:
   List the URLs of any online resources other than the course text and
   the official Python language documentation that you used to complete
   this assignment.
"""

def mean(nums: list[int]) -> float|None:
    """
    Compute the mean (average) of a list of integers.

    Inputs:
        nums (list[int]): Not necessarily in sorted order
    """
    if len(nums) == 0:
        return None
    else:
        return sum(nums) / len(nums)

def median(nums: list[int]) -> tuple[int,int]|int|None:
    """
    Compute the median of a list of integers.

    Inputs:
        nums (list[int]): Not necessarily in sorted order

    Returns (float): The middlemost element. If the list has even length,
        the result is the pair of the two middlemost elements.
    """
    nums.sort()

    if len(nums) == 0:
        return None
    elif len(nums) % 2 == 0:
        return (nums[(len(nums)//2) - 1], nums[len(nums)//2])
    else:
        return nums[(len(nums) // 2)]

def mode(nums: list[int]) -> list[int]:
    """
    Compute the mode(s) of a list of integers.

    Inputs:
        nums (list[int]): Not necessarily in sorted order

    Returns (list[int]): The most common element(s)
    """
    if len(nums) == 0:
        return []
    else:
        count = {}
        for item in nums:
            if item not in count:
                count[item] = 1
            else:
                count[item] += 1
    
    max_value = max(count.values())
    
    result = []
    for key, value in count.items():
        if value == max_value:
            result.append(key)

    return result

