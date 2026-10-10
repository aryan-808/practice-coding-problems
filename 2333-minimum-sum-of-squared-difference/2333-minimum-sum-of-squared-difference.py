class Solution:
    def minSumSquareDiff(self, nums1: list[int], nums2: list[int],
                         k1: int, k2: int) -> int:
        arr = [abs(a - b) for a, b in zip(nums1, nums2)]
        k = k1 + k2

        if k >= sum(arr):
            return 0

        lo, hi = 0, max(arr)

        while lo < hi:
            mid = (lo + hi) // 2
            need = sum(max(0, x - mid) for x in arr)

            if need <= k:
                hi = mid
            else:
                lo = mid + 1

        arr = [min(x, lo) for x in arr]
        k -= sum(max(0, x - lo) for x in
                 [abs(a - b) for a, b in zip(nums1, nums2)])

        for i in range(len(arr)):
            if k > 0 and arr[i] == lo:
                arr[i] -= 1
                k -= 1
        return sum(x * x for x in arr)