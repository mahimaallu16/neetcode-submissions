class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        li=set()
        for num in nums:
            if num in li:
                return True
            li.add(num)
        return False
        