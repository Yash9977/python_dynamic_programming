"""Problem Statement: Valid Parentheses in an Expression
Given a string s representing an expression containing various types of brackets:
{}, (), and [], the task is to determine whether the brackets in the expression are
balanced or not. A balanced expression is one where every opening bracket has a
corresponding closing bracket in the correct order.
Examples:
Example 1:
Input:
s = "[{()}]"
Output:
true
Explanation: All the brackets are well-forme"""
def is_valid(s):
    stack=[]
    for ch in s:
        if ch=='(' or ch =='[' or ch=='{':
            stack.append(ch)

        else:
            if not stack :
                return False
            top =stack.pop()
            if ch ==')' and top!='(':
                return False
            if ch ==']' and top!='[':
                return False
            if ch =='}' and top!='{':
                return False

    return len(stack)==0

#s = "[{()}]" 
s="[]()"
if is_valid(s):
    print("valid")
else:
    print("Invalid")        