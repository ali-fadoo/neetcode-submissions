class Solution:
    def isValid(self, s: str) -> bool:
        mapping = { ')' : '(', '}' : '{', ']' : '[' }
        stack = []
        for char in s:         #go to a character in the given string we are checking 
            if char in mapping:  #check if the character is in the dictionary mapping
                if stack and stack[-1] == mapping[char]:
                    stack.pop()                      #compare stack and stac -1 to the char
                else:
                    return False
            else:
                stack.append(char)
        return not stack
            




        