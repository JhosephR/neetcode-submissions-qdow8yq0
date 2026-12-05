class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        hashSet = set()
        l = 0
        for r in range(len(nums)):
            if nums[r] in hashSet:
                return True
            hashSet.add(nums[r])

            if len(hashSet) > k:
                hashSet.remove(nums[l])
                l += 1
        return False