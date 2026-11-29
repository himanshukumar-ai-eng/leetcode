
class Solution:
    def friendRequests(self, n: int, restrictions: list[list[int]], requests: list[list[int]]) -> list[bool]:

        parent = list(range(n))

        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        ans = []

        for u, v in requests:
            pu = find(u)
            pv = find(v)

            if pu == pv:
                ans.append(True)
                continue

            possible = True

            for x, y in restrictions:
                px = find(x)
                py = find(y)

                if (pu == px and pv == py) or (pu == py and pv == px):
                    possible = False
                    break

            if possible:
                parent[pu] = pv
                ans.append(True)
            else:
                ans.append(False)

        return ans
