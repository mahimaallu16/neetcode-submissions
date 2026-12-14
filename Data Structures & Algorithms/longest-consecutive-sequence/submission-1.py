class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        maxc=0
        numset=set(nums)
        for num in numset:
            if num-1 not in numset:
                count=0
                curr=num
                while curr in numset:
                    count+=1
                    curr=curr+1
                maxc=max(maxc,count)
        return maxc

        