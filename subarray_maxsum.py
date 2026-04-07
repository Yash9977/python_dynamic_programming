"""
Maximum Subarray Sum Kadane Algorithm
Problem Statement: Given an array arr[], the task is to find the subarray
that has the maximum sum and return its sum.
Examples
Example 1:
Input: arr[] = {2, 3, -8, 7, -1, 2, 3}
Output: 11
Explanation: The subarray {7, -1, 2, 3} has the largest sum 11.
Example 2:
Input: arr[] = {-2, -4}
Output: -2
Explanation: The subarray {-2} has the largest sum -2.
Example 3:
Input: arr[] = {5, 4, 1, 7, 8}
Output: 25
Explanation: The subarray {5, 4, 1, 7, 8} has the largest sum 25."""
arr= [2, 3, -8, 7, -1, 2, 3]
max_sum = arr[0]
current_sum = 0

for num in arr:
    current_sum += num
    max_sum = max(max_sum, current_sum)

    if current_sum < 0:
        current_sum = 0

print("Maximum Subarray Sum:", max_sum)