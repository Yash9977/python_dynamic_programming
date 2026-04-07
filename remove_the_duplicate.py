"""Remove duplicates from Sorted Array
Problem Statement: Given a sorted array arr[] of size n, the goal is to
rearrange the array so that all distinct elements appear at the beginning in
sorted order. Additionally, return the length of this distinct sorted subarray.
Note: The elements after the distinct ones can be in any order and hold any
value, as they don’t affect the result.
Examples
Example 1:
Input: arr[] = [2, 2, 2, 2, 2]
Output: [2]
Explanation: All the elements are 2, so only one instance of 2 is kept.
Example 2:
Input: arr[] = [1, 2, 2, 3, 4, 4, 4, 5, 5]
Output: [1, 2, 3, 4, 5]
Explanation: All distinct elements are extracted and placed at the beginning
in sorted order.
"""
arr=[2, 2, 2, 2, 2]
# arr = [1, 2, 2, 3, 4, 4, 4, 5, 5]
duplicate=[]
for i in range(len(arr)):
    if i < len(arr) - 1 and arr[i]!=arr[i+1]:
        duplicate.append(arr[i])
duplicate.append(arr[i])
for i in  range(len(duplicate)):
    print(duplicate[i])        


