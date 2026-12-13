class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        present = [False] * 128
        left = 0
        max_len = 0

        for right, ch in enumerate(s):
            idx = ord(ch)

            while present[idx]:
                present[ord(s[left])] = False
                left += 1

            present[idx] = True
            max_len = max(max_len, right - left + 1)

        return max_len