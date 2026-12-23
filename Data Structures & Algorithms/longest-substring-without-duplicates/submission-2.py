class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l = 0
        charSet = set()
        max_length = 0

        for r , c in enumerate(s):
            while c in charSet :
                charSet.remove(s[l])
                l += 1
            charSet.add(c)
            max_length = max(max_length , len(charSet))
        return max_length