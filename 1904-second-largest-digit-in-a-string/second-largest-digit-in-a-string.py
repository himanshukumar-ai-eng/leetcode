class Solution:
    def secondHighest(self, s: str) -> int:
        ans = []
        for ch in s:
            if ch.isdigit() and ch not in ans:
                ans.append(ch)
        ans.sort()
        if len(ans) < 2:
            return -1
        return int(ans[-2])
       