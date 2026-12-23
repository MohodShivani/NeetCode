Given two strings s and t, return true if the two strings are anagrams of each other, otherwise return false.
Two strings are anagrams if they contain the same characters, with each character appearing the same number of times, regardless of order.

Example 1:
Input: s = "racecar", t = "carrace"
Output: true

Solution:
def isAnagram(self, s: str, t: str) -> bool:
        return ''.join(sorted(s)) == ''.join(sorted(t))

OR

Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        countS, countT = {}, {}

        for i in range(len(s)):
            countS[s[i]] = 1 + countS.get(s[i], 0)
            countT[t[i]] = 1 + countT.get(t[i], 0)
        return countS == countT
