/*
 * Shortest Unsorted Continuous Subarray (Medium)
 * Tags: Array, Two Pointers, Stack, Greedy, Sorting, Monotonic Stack
 * Runtime: 27 ms, Memory: 20.8 MB
 * LeetCode: https://leetcode.com/problems/shortest-unsorted-continuous-subarray/
 */
class Solution:
    def findUnsortedSubarray(self, nums: list[int]) -> int:
        minQueue = []
        maxQueue = []

        left = len(nums)
        right = -1

        for ind in range(len(nums)):
            while minQueue and nums[minQueue[-1]] > nums[ind]:
                curMin = minQueue.pop()
                if curMin < left: left = curMin
            minQueue.append(ind)


        for ind in range(len(nums)-1, -1, -1):
            while maxQueue and nums[maxQueue[-1]] < nums[ind]:
                curMax = maxQueue.pop()
                if right < curMax: right = curMax

            maxQueue.append(ind)

        return max(0, right - left + 1)