class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        letters = set()         #set holding all the letters without repeats
        best, start = 0, 0
        for end in range(len(s)):
            while s[end] in letters:        #repeat if its already in letters
                letters.remove(s[start])
                start = start + 1
            letters.add(s[end])
            best = max(best, end - start + 1)
        return best





                    
                    



    





    #make an empty dictionary and store every character in it one by one and check of the next character is in it, if it is reset count and keep updating max eveerytime it surpasses count
        