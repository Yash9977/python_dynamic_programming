"""Remove All Occurrences of an Element in an Array
Problem Statement: Given an integer array arr[] and an integer ele, the task
is to remove all occurrences of ele from arr[] in-place and return the count
of elements that are not equal to ele.
Additionally, if there are k elements not equal to ele, then arr[] should be
modified such that the first k elements contain those not equal to ele, while
the remaining elements can be anything.
Note: The order of the first k elements may change.
Examples
Example 1:
Input: arr[] = [3, 2, 2, 3], ele = 3
Output: 2
Explanation:
•There are 2 elements (2, 2) not equal to 3.
•Modify arr[] such that the first 2 elements contain 2.
o o ply
Example 2:
Input: arr[] = [0, 1, 3, 0, 2, 2, 4, 2], ele = 2
Output: 5
Explanation:
•There are 5 elements (0, 1, 3, 0, 4) not equal to 2.
•Modify arr[] so that the first 5 elements contain these numbers.
Modified arr[]: [0, 1, 3, 0, 4, _, _, _]
0"""
arr = [0, 1, 3, 0, 2, 2, 4, 2]
element = int(input("enter the element:"))
not_same=0
for num in range(len(arr)):
    if element !=arr[num]:
        not_same=not_same+1
print(not_same)        