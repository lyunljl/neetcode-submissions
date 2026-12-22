class Solution:
    def trap(self, height: List[int]) -> int:
        #eduardo 
        # use two pointer
        # using hint trapped water eq: min(height[l],height[r]) - height[i]
        # calculate if trapped water exists at each i and keep adding up to output

        if not height:
            return 0

        output = 0
        l = 0
        r = len(height)-1
        Maxleft = height[l]
        Maxright = height[r]
        
        while l < r:
           if Maxleft < Maxright:
                l+=1 
                Maxleft = max(Maxleft,height[l])
                output += Maxleft - height[l]
           else:
                r-=1
                Maxright = max(Maxright,height[r])
                output += Maxright - height[r]
    
        return output
            


