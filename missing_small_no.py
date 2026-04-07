"""Find Smallest Missing Positive Number
Problem Statement: Given an unsorted array arr[] containing both positive
and negative elements, the task is to find the smallest positive number
missing from the array.
Note: You can modify the original array.
Examples
Example 1:
Input: arr[] = {2, -3, 4, 1, 1, 7}
Output: 3
Explanation: The positive numbers in sorted order are {1, 2, 4, 7}. The
smallest missing positive number is 3.
Example 2:
Input: arr[] = {5, 3, 2, 5, 1}
Output: 4
Explanation: The positive numbers in sorted order are {1, 2, 3, 5, 5}. The
smallest missing positive number is 4."""

arr = [5, 3, 2, 5, 1]
"""arr =sorted(arr)
#print(arr)
missing=1

for i in arr:
    if i== missing:
        missing=missing+1

print("missing smallest no :",missing)"""

n=len(arr)
print(n)       
last_element=arr[n-1] 
print(last_element)