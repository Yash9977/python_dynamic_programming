"""Subset Sum Problem
Problem Statement: Given an array arr[] of non-negative integers and a
value sum, the task is to check if there is a subset of the given array whose
sum is equal to the given sum.
Examples:
• Input: arr[] = {3, 34, 4, 12, 5, 2}, sum = 9 Output: True Explanation:
There is a subset (4, 5) with sum 9.
• Input: arr[] = {3, 34, 4, 12, 5, 2}, sum = 30 Output:False Explanation:
There is no subset that adds up to 30."""
arr= [3, 34, 4, 12, 5, 2]
sum = 9
for i in range(len(arr)):
    for j in range(len(arr)):
        if sum == arr[i]+arr[j]:
            print(arr[i],arr[j])
            