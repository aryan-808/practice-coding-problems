class Solution:
    def totalNumbers(self, digits: List[int]) -> int:
        ans = set()
        n = len(digits)

        def backtrack(curr, used):
            if len(curr) == 3:
                if curr[0] != 0 and curr[2] % 2 == 0:
                    num = curr[0] * 100 + curr[1] * 10 + curr[2]
                    ans.add(num)
                return

            for i in range(n):
                if used[i]:
                    continue

                used[i] = True
                curr.append(digits[i])

                backtrack(curr, used)

                curr.pop()
                used[i] = False

        backtrack([], [False] * n)
        return len(ans)