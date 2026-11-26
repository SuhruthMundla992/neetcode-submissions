class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        results = []
        prefix = []
        suffix = []
        for i in range(len(nums)):
            if i == 0:
                prefix.append(1)
            else:
                prefix.append(nums[i-1]*prefix[i-1])
        
        for j in range(len(nums) -1, -1,-1):
            if j == len(nums) - 1:

                suffix.append(1)
            else:
                suffix.append(nums[j+1] * suffix[-1])

        suffix = suffix[::-1]

        for p in range(len(nums)):
            results.append(prefix[p] * suffix[p])
        
        return results




            
        



        