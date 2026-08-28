class Solution(object):
    def twosum(self, nums:list[int],target:int)-> list[int]:
        '''
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        '''
        nums_map = {}
        for i, num in enumerate(nums):
            missing_num = target - num
            if missing_num in nums_map:
                return [nums_map[missing_num],i]
            nums_map[num] = i
        return []

    def brute_force(self, nums:list[int], target:int)-> list[int]:
        '''
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        '''
        for i in range(len(nums)):
            for j in range(i+1,len(nums)):
                if nums[i] + nums[j] == target:
                    return [i,j]
        return []

nums = [3,3]
target = 6
solution = Solution()
result = solution.twosum(nums, target)
print(result) 