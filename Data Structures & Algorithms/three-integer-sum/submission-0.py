class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        result = []

        for i, num in enumerate(nums):
            if i > 0 and num == nums[i-1]:
                continue
            pointer1 = i+1
            pointer2 = len(nums) -1
            while pointer1 < pointer2:
                sums = num + nums[pointer1] + nums[pointer2]
                if sums > 0:
                    pointer2 = pointer2 -1
                elif sums < 0:
                    pointer1 = pointer1+1
                else:
                    packet = [num,nums[pointer1],nums[pointer2]]
                    result.append(packet)
                    pointer1+=1
                    while nums[pointer1] == nums[pointer1-1] and pointer1<pointer2:
                        pointer1+=1
        return result





        