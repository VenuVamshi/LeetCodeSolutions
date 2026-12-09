class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # Anagrams must of same length
        if len(s) != len(t): return False
        # create freq list of 26 size and enumerate it
        freq = [0] * 26
        for i in range (len(s)):
            freq[ord(s[i]) - ord('a')] += 1
            freq[ord(t[i]) - ord('a')] -= 1

        return all(count == 0 for count in freq)