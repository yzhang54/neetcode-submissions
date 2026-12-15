class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # the window maintains non-duplicate subtring, right keeps adding new characte, while there is duplicate letter in the window, we shrink the left side.
        # time complexity is n 
        left= 0
        maxLen = 0
        window = set()

        for right in range(len(s)):
            while s[right] in window:
                window.remove(s[left])
                left += 1
            window.add(s[right])
            maxLen = max(maxLen, right-left+1)

        return maxLen