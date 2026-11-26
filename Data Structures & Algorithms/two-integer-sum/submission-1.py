class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        nums_dict = {}
        index = []
        for i in range(len(nums)):
            if nums[i] not in nums_dict:
                nums_dict[target - nums[i]] = i
            else:
                index.append(nums_dict[nums[i]])
                index.append(i)
                

        return index