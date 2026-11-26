class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hash1 = {}
        for i in nums:
            if i not in hash1:
                hash1[i] = 1
            else:
                hash1[i] +=1
        buckets = []
        for i in range(len(nums)+1):
            buckets.append([])
        for num in hash1:
            freq = hash1[num]
            buckets[freq].append(num)

        output = []
        for i in range(len(buckets)-1,0,-1):
            for num in buckets[i]:
                output.append(num)
                if len(output) == k:
                    return output


            

        
        
        