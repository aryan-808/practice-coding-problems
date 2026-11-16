class Solution:
    def digitSum(self, s: str, k: int) -> str:
        def solve(arr):
            if len(arr) <= k:
                return arr
            res = []
            for i in range(0, len(arr), k):
                x = str(sum(int(c) for c in arr[i:i+k]))
                res.append(x)
            return solve("".join(res))
        return solve(s)
