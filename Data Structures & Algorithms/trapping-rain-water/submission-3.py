class Solution:
    def trap(self, height: List[int]) -> int:
        if not height:
            return 0
        left = 0 
        right = len(height) -1
        Lmax = height[left]
        Rmax = height[right]
        result =0
        while left<right:
            if Lmax<Rmax:
                left+=1
                Lmax = max(Lmax,height[left])
                result += Lmax - height[left] 
            

            else:
                right-=1
                Rmax = max(Rmax,height[right])
                result+= Rmax - height[right]
        return result






        