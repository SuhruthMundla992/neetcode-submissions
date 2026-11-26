class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hash1 = {}
        for i in strs:
            count = [0] *26
            for s in i:
                count[ord(s)-ord("a")] +=1
            if tuple(count) not in hash1:
                hash1[tuple(count)] = []
            hash1[tuple(count)].append(i)

        
        return list(hash1.values())

            


            

        