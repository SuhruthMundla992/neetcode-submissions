class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0
        new_set = set(nums)
        count = 1
        for i in new_set:
            second_count = 1
            next_value = i+1
            if i - 1 in new_set:
                continue
            else:
                while next_value in new_set:
                    second_count+=1
                    next_value+=1
                    if second_count > count:
                        count = second_count

        return count

                    

        