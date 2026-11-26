class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        k_map = {}
        output_list = []
        for i in nums:
            if i not in k_map: 
                k_map[i] = 1
            else:
                k_map[i] +=1
        for i in range(k):
            max_key = max(k_map, key=k_map.get)
            output_list.append(max_key)
            del k_map[max_key]
        return output_list



