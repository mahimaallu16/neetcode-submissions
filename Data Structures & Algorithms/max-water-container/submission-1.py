class Solution:
    def maxArea(self, heights: List[int]) -> int:
        mini=float('inf')
        maxi=float('-inf')
        l=0
        r=len(heights)-1
        while l<r:
            diff=r-l
            mini=min(heights[l],heights[r])*diff
            maxi=max(maxi,mini)
            if heights[l]<heights[r]:
                l+=1
            else:
                r-=1
        return maxi


        