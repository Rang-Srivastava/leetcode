class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        high = 0
        low = 0
        mp = {}
        res = 0
        n = len(s)

        for i in range(n):
            mp[s[high]] = mp.get(s[high], 0) + 1
            high += 1

            while len(mp) < high - low:
                mp[s[low]] -= 1

                if mp[s[low]] == 0:
                    del mp[s[low]]

                low += 1

            k = high - low
            res = max(res, k)

        return res