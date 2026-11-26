class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        Mydict = {}
        for i in nums:
            if i in Mydict:
                return True;
            else:
                Mydict[i] = i
        
        return False;

        