class Solution:
    def reverseParentheses(self, s: str) -> str:
        # edge cases: empty string
        # stack stores unfinished strings
        # "(": we need to push string to stack
        # ")": we need to reverse string, and we are done with the current level, we need to go back to previous level

        stack = []
        currentStr = ""
        for letter in s:
            if letter == "(":
                stack.append(currentStr)
                currentStr = ""
            elif letter == ")":
                currentStr = currentStr[::-1]
                prevStr = stack.pop()
                currentStr = prevStr + currentStr
            else:
                currentStr += letter 
        
        return currentStr


