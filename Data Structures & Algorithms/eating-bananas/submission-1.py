class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        maxi=max(piles)
        l=1
        r=maxi
        ans=0
        while l<=r:
            mid=(l+r)//2
            total=0
            for num in piles:
        
                total+=(num+mid-1)//mid
            if total<=h:
                ans=mid
                r=mid-1
            else:
                l=mid+1
        return ans
        