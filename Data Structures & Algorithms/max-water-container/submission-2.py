class Solution:
    def maxArea(self, heights: List[int]) -> int:
        #eduardo 
        #create left and right pointer
        #iterate through list until all areas seen, keep track of highest left & right most value
        # if left < right is not true any more move the right pointer and start again
        # move pointers based on which bar has the shortest height

        left = 0 #start of list
        right = len(heights)-1 #end of list
        max_area = 0
        while left < right:
            #width -> right - left
            #height -> min(heights[left],heights[right]) -> avoid water spilling over
            cur_area = (right-left) * min(heights[left], heights[right])

            if cur_area > max_area:
                max_area = cur_area
            
            if heights[left] > heights[right]:
                right-=1
            else:
                left+=1
        return max_area
