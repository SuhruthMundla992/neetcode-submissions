class Solution:
    def maxArea(self, heights: List[int]) -> int:
        point1 = 0
        point2 = len(heights) -1
        area = min(heights[point1],heights[point2]) *(point2 -point1)
        while point1 < point2:
            temp_area = min(heights[point1],heights[point2]) *(point2 -point1)
            if temp_area >= area:
                area = temp_area
            if min(heights[point1],heights[point2]) == heights[point1]:
                point1+=1
            elif min(heights[point1],heights[point2]) == heights[point2]:
                point2-=1
            else:
                point1 += 1
        return area
        