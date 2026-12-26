class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        #eduardo
        # we use a set instead of a list because of faster time
        # set look up time O(1)
        # list look up time O(n)
        seen_items = set()
        l = 0
        longest = 0

        for r in range(len(s)):
            while s[r] in seen_items:
                seen_items.remove(s[l])
                l+=1
            seen_items.add(s[r])
            longest = max(longest, len(s[l:r+1]))
        return longest


