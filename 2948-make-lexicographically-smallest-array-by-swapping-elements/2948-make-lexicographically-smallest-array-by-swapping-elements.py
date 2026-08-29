class Solution:
    def lexicographicallySmallestArray(self, nums: List[int], limit: int) -> List[int]:
        n = len(nums)

        pairs = [(nums[i], i) for i in range(n)]
        pairs.sort()

        ans = [0] * n

        start = 0

        for i in range(1, n + 1):

            if i == n or pairs[i][0] - pairs[i - 1][0] > limit:

                values = []
                indices = []

                for j in range(start, i):
                    values.append(pairs[j][0])
                    indices.append(pairs[j][1])

                indices.sort()

                for k in range(len(indices)):
                    ans[indices[k]] = values[k]

                start = i

        return ans