class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        letters = set()
        start, best = 0, 0
        for end in range(len(s)):
            while s[end] in letters:
                letters.remove(s[start])
                start = start + 1
            letters.add(s[end])
            best = max(best, end - start + 1)
        return best


                    
                    



    


    #make an empty set and store every character in it one by one and check of the next character is in it, if it is then start removing the characters from the left side until the repeat is gone, then add the repeated character at the end
        