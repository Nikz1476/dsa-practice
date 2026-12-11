class Solution:
    def sortedSquares(self, nums: list[int]) -> list[int]:
        #BF - O(n logn)
        # def square(x):
        #     return x * x
        # for i in range(len(nums)):
        #     nums[i] = square(nums[i])

        # nums.sort()
        # return nums

        #two pointers
        n = len(nums)
        result = [0] * n

        left = 0
        right = n - 1
        pos = n - 1

        while left <= right:

            if abs(nums[left]) > abs(nums[right]):
                result[pos] = nums[left] * nums[left]
                left += 1

            else:
                result[pos] = nums[right] * nums[right]
                right -= 1

            pos -= 1

        return result
