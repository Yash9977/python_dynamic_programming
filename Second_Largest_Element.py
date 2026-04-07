"""Second Largest Element in an Array
Problem Statement: Given an array of positive integers arr[] of size n, the
task is to find the second largest distinct element in the array.
Note: If the second largest element does not exist, return -1.
Examples:
• Input: arr[] = [12, 35, 1, 10, 34, 1] Output: 34 Explanation: The largest
element of the array is 35 and the second largest element is 34.
• Input: arr[] = [10, 5, 10] Output: 5 Explanation: The largest element of
the array is 10 and the second largest element is 5.
• Input: arr[] = [10, 10, 10] Output: -1 Explanation: The largest element
of the array is 10, but there is no second largest element."""
arr= [12, 35, 1, 10, 34, 1]
max_1=arr[0]
second_largest=0
"""
largest=arr[-1]
for num in range(len(arr)):
    if largest<arr[num]:
        largest=arr[num]
print(largest)
for num in range(len(arr)-2,-1,-1):
    if largest!=arr[num]:
        second_largest=arr[num] 
        break
print(second_largest)        
"""
for num in range(len(arr)):
    if arr[num]>max_1:
        max_1=arr[num]
max_2=min(arr)
print(max_2)
for num in range(len(arr)):
    if arr[num>max_2] and arr[num]<max_1:
        max_2=arr[num]
print(max_2)