class Solution:
    def maxArea(self, heights: List[int]) -> int:
        #eduardo
        #use two pointer l,r
        #calculate the area min(height[l], height[r]) * (r-l) 
        #increment the minimum of the pointers (l or r)
        #keep track of the max area as you go

        l = 0 #first index
        r = len(heights)-1 #final index
        max_area = 0 #update as we goooo
        while l < r: # stops when whole list has been scanned
            current_area = min(heights[l] , heights[r]) * (r-l)

            if current_area > max_area:
                max_area = current_area
            elif heights[l] < heights[r]:
                l+=1
            else:
                r-=1
        
        return max_area
            
        