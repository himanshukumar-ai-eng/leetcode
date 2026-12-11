
class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n = len(s)

        matched0 = 0
        matched1 = 0

        for ch in t:
            old0 = matched0
            old1 = matched1

            # Match without replacement
            if old0 < n and s[old0] == ch:
                matched0 = old0 + 1

            # Match with at most one replacement
            if old1 < n and s[old1] == ch:
                matched1 = old1 + 1

            # Use one replacement
            if old0 < n:
                matched1 = max(matched1, old0 + 1)

        return matched1 == n
