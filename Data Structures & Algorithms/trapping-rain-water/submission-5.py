class Solution:
    def trap(self, height: List[int]) -> int:
        if not height: return 0
        n = len(height)
        l = 0
        r = n-1
        maxL = height[l]
        maxR = height[r]

        cal = 0 
        while(l<r):
            if maxL < maxR:
                l+=1
                maxL = max(maxL,height[l])
                com = maxL - height[l]
                cal += com
            else: 
                r-=1
                maxR = max(maxR,height[r])
                com = maxR - height[r]
                cal += com 
        return cal


                
